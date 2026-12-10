"""Link preview cards for Zensical (like Ghost bookmark cards).

Put a link on a line by itself with the text "card":

    [card](https://www.oreilly.com/videos/linux-networking-and/9780135378489/)

For an affiliate link, the card links to the affiliate URL but takes its
title, text and image from the real page. impact.com links that hold the page
in ?u=... work as is. For short links, add the real page in quotes:

    [card](https://oreilly.pxf.io/AbC123 "https://www.oreilly.com/videos/...")

At build time the page's OpenGraph title, description and image are fetched
once and saved in link-cards.json (repo root). Later builds read that file
and never touch the network. Edit an entry there to change what a card
shows, or delete it to fetch it again.
"""

import gzip
import html
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import parse_qs, urljoin, urlparse

from markdown import Extension
from markdown.preprocessors import Preprocessor

CARD_RE = re.compile(
    r'^ {0,3}\[card\]\(\s*<?(https?://[^)\s>]+)>?(?:\s+"([^"]+)")?\s*\)\s*$',
    re.I,
)
# Affiliate links that carry the real page in a query parameter (impact.com uses u=)
DEST_PARAMS = ("u", "url", "murl", "dest", "destination")
# Tried in order. Some sites (O'Reilly included) block scripts that claim to be
# a browser but still answer link-preview crawlers, so that UA is the backup.
USER_AGENTS = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    "facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)",
)
ISBN_RE = re.compile(r"/(97[89]\d{10})(?:/|$)")
OREILLY_COVER = "https://www.oreilly.com/library/cover/{}/1200w630h/"
_lock = threading.Lock()


class _MetaParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.meta = {}
        self.icon = None
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "meta":
            key = (a.get("property") or a.get("name") or "").lower()
            if key and "content" in a and key not in self.meta:
                self.meta[key] = a["content"].strip()
        elif tag == "link" and "icon" in a.get("rel", "").lower() and not self.icon:
            self.icon = a.get("href")
        elif tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "head":
            raise StopIteration

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def _isbn(url):
    m = ISBN_RE.search(urlparse(url).path)
    return m.group(1) if m else None


def _candidates(url):
    """The page, then O'Reilly's short form /videos/-/ISBN/ (same page, other path)."""
    urls = [url]
    isbn = _isbn(url)
    host = urlparse(url).hostname or ""
    if isbn and host.endswith("oreilly.com"):
        kind = urlparse(url).path.strip("/").split("/")[0] or "videos"
        short = f"https://www.oreilly.com/{kind}/-/{isbn}/"
        if short != url:
            urls.append(short)
    return urls


def _get(url, timeout, agent):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": agent,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "gzip",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read(4_000_000)
        if resp.headers.get("Content-Encoding", "").lower() == "gzip":
            raw = gzip.decompress(raw)
        charset = resp.headers.get_content_charset() or "utf-8"
        return raw.decode(charset, errors="replace"), resp.geturl()


def _parse(body, final_url):
    p = _MetaParser()
    try:
        p.feed(body)
    except StopIteration:
        pass
    m = p.meta

    og_title = m.get("og:title") or m.get("twitter:title")
    title = og_title or p.title.strip()
    desc = m.get("og:description") or m.get("twitter:description") or m.get("description", "")
    desc = re.sub(r"\s*-\s*Selection from .*$", "", desc, flags=re.S)  # O'Reilly suffix
    image = m.get("og:image") or m.get("og:image:url") or m.get("twitter:image", "")
    host = urlparse(final_url).hostname or ""
    site = m.get("og:site_name") or host.removeprefix("www.")
    icon = urljoin(final_url, p.icon) if p.icon else f"https://{host}/favicon.ico"

    if not og_title:
        # A bot-check or error page has a <title> but no og:title. Never cache that.
        raise ValueError(f"no og:title (page title was {p.title.strip()[:60]!r})")
    isbn = _isbn(final_url)
    if not image and isbn and host.endswith("oreilly.com"):
        image = OREILLY_COVER.format(isbn)
    return {
        "title": html.unescape(title).strip(),
        "description": html.unescape(desc).strip(),
        "image": urljoin(final_url, image) if image else "",
        "site": site,
        "icon": icon,
    }


def fetch_metadata(url, timeout):
    """Try each URL form with each user agent, 2 rounds. Raise the last error."""
    errors = []
    for attempt in range(2):
        for agent in USER_AGENTS:
            for candidate in _candidates(url):
                try:
                    return _parse(*_get(candidate, timeout, agent))
                except urllib.error.HTTPError as exc:
                    errors.append(f"HTTP {exc.code} {candidate} [{agent[:20]}]")
                except Exception as exc:
                    errors.append(f"{type(exc).__name__}: {exc} {candidate} [{agent[:20]}]")
        if attempt == 0:
            time.sleep(2)
    raise RuntimeError("; ".join(errors[-4:]))


def fallback_card(url):
    """Card data when the fetch fails: O'Reilly cover from the ISBN, no text. Not cached."""
    isbn = _isbn(url)
    if isbn and (urlparse(url).hostname or "").endswith("oreilly.com"):
        return {
            "title": "See this course on O'Reilly",
            "description": "",
            "image": OREILLY_COVER.format(isbn),
            "site": "O'Reilly Media",
            "icon": "https://www.oreilly.com/favicon.ico",
        }
    return {}


def inline_card(text):
    """Card data typed in the Markdown: "ISBN | Title | Description". No fetch.

    The first field can also be an image URL, or left empty for no picture.
    """
    first, _, rest = text.partition("|")
    title, _, desc = rest.partition("|")
    first = first.strip()
    data = {"title": title.strip(), "description": desc.strip()}
    if re.fullmatch(r"97[89]\d{10}", first):
        data.update(
            image=OREILLY_COVER.format(first),
            site="O'Reilly Media",
            icon="https://www.oreilly.com/favicon.ico",
        )
    elif first.startswith(("http://", "https://")):
        data["image"] = first
    return data


def preview_source(link, explicit=None):
    """Page to build the card from. The card itself always links to `link`.

    1. A second URL in quotes wins: [card](AFFILIATE "https://real-page")
    2. Else a destination URL inside the link's query (?u=https://...)
    3. Else the link itself
    """
    if explicit:
        return explicit
    query = parse_qs(urlparse(link).query)
    for key in DEST_PARAMS:
        for value in query.get(key, []):
            if value.startswith(("http://", "https://")):
                return value
    return link


def _http_only(url):
    """Keep only http(s) URLs for images, so a page can't feed in data: or javascript: URLs."""
    return url if urlparse(url or "").scheme in ("http", "https") else ""


def _shorten(text, limit):
    text = " ".join(text.split())
    return text if len(text) <= limit else text[: limit].rsplit(" ", 1)[0] + "…"


def render_card(url, data):
    e = html.escape
    host = (urlparse(url).hostname or url).removeprefix("www.")
    title = data.get("title") or url
    desc = _shorten(data.get("description", ""), 220)
    site = data.get("site") or host
    icon = _http_only(data.get("icon"))
    image = _http_only(data.get("image"))
    parts = [
        '<div class="link-card-wrap">',
        f'<a class="link-card" href="{e(url)}" target="_blank" rel="noopener">',
        '<span class="link-card__body">',
        f'<span class="link-card__title">{e(title)}</span>',
    ]
    if desc:
        parts.append(f'<span class="link-card__desc">{e(desc)}</span>')
    parts.append('<span class="link-card__meta">')
    if icon:
        parts.append(
            f'<img class="link-card__icon off-glb" src="{e(icon)}" alt="" '
            'width="16" height="16" loading="lazy" referrerpolicy="no-referrer">'
        )
    parts.append(f"<span>{e(site)}</span></span></span>")
    if image:
        parts.append(
            '<span class="link-card__thumb">'
            f'<img class="off-glb" src="{e(image)}" alt="" loading="lazy" referrerpolicy="no-referrer">'
            "</span>"
        )
    parts.append("</a></div>")
    return "".join(parts)


class LinkCardPreprocessor(Preprocessor):
    def __init__(self, md, cache_file, timeout):
        super().__init__(md)
        self.cache_file = cache_file
        self.timeout = timeout

    def _load(self):
        try:
            with open(self.cache_file, encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}

    def _save(self, url, data):
        cache = self._load()
        cache[url] = data
        tmp = f"{self.cache_file}.{os.getpid()}.tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dict(sorted(cache.items())), f, indent=2, ensure_ascii=False)
            f.write("\n")
        os.replace(tmp, self.cache_file)

    def _lookup(self, url):
        with _lock:
            data = self._load().get(url)
            if data:
                return data
            try:
                data = fetch_metadata(url, self.timeout)
            except Exception as exc:  # network error, bot block, bad HTML
                print(f"link-cards: could not fetch {url}\n  {exc}\n"
                      "  Showing the cover only. Add it to link-cards.json by hand "
                      "or rebuild later.", file=sys.stderr)
                return fallback_card(url)
            self._save(url, data)
            return data

    def run(self, lines):
        out = []
        for line in lines:
            m = CARD_RE.match(line)
            if not m:
                out.append(line)
                continue
            url, extra = m.group(1), m.group(2)
            if extra and "|" in extra:
                data = inline_card(extra)
            else:
                data = self._lookup(preview_source(url, extra))
            placeholder = self.md.htmlStash.store(render_card(url, data))
            out.extend(["", placeholder, ""])
        return out


class LinkCardExtension(Extension):
    def __init__(self, **kwargs):
        self.config = {
            "cache_file": ["link-cards.json", "JSON file that stores fetched card data"],
            "timeout": [15, "Seconds to wait for a page when fetching"],
        }
        super().__init__(**kwargs)

    def extendMarkdown(self, md):
        md.preprocessors.register(
            LinkCardPreprocessor(
                md, self.getConfig("cache_file"), float(self.getConfig("timeout"))
            ),
            "link_cards",
            24,  # after fenced code is stashed, so examples in code blocks stay as text
        )


def makeExtension(**kwargs):
    return LinkCardExtension(**kwargs)
