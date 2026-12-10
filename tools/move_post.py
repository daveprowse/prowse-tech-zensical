#!/usr/bin/env python3
"""Move a post (or a whole folder of posts) inside docs/ and fix every link.

Usage (run from the repo root):

    python tools/move_post.py SRC DEST [--dry-run] [--label "Nav Name"]

SRC and DEST are paths inside docs/ (the leading "docs/" is optional).
It works like `mv`:

    # move one post into another category folder
    python tools/move_post.py Debian/debian10-server.md Ubuntu/

    # move and rename one post
    python tools/move_post.py KVM/test.md KVM/kvm-test.md

    # rename a whole category folder (and its nav label)
    python tools/move_post.py Kea Kea-DHCP --label "Kea DHCP Server"

    # nest a folder inside another one
    python tools/move_post.py Kea Networking/

What it does:
  * moves the file(s) with `git mv` (falls back to a plain move outside git),
    including any images or PDFs that live inside a moved folder;
  * rewrites relative links and image paths in every other .md file that
    point at the moved file(s), and the relative links inside the moved
    file(s) so they still point at the same targets;
  * updates docs/SUMMARY.md: the path in the post's line is changed, and a
    single post moved to another folder is moved into that folder's nav
    section (placed by its front-matter date, newest first). A renamed
    folder's section label is changed when it matched the old folder name,
    or always when --label is given.

Left alone: web links (http://, mailto:, ...), absolute /paths, #anchors,
anything in fenced code blocks or `inline code`, and snippet includes
(--8<-- "..."), which resolve against base_path, not the page.

Always try --dry-run first. Nothing is written in dry-run mode.
"""

import argparse
import os
import posixpath
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

DOCS = "docs"
NAV = "SUMMARY.md"

# [text](url "title") / ![alt](url) - url may be wrapped in <...>
INLINE_RE = re.compile(r'(!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*)(<[^>]*>|[^)\s]+)((?:\s+(?:"[^"]*"|\'[^\']*\'))?\s*\))')
# [ref]: url "title"
REFDEF_RE = re.compile(r'^(\s{0,3}\[[^\]]+\]:\s*)(<[^>]*>|\S+)(.*)$')
# <img src="..."> / <a href="...">
HTML_RE = re.compile(r'(\b(?:src|href)\s*=\s*)(["\'])([^"\']*)(\2)')
FENCE_RE = re.compile(r'^\s*(```|~~~)')
CODE_SPAN_RE = re.compile(r'(`+)(?:(?!\1).)+?\1')
SCHEME_RE = re.compile(r'^[a-zA-Z][a-zA-Z0-9+.-]*:')


def die(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def rel_to_docs(p):
    p = p.replace("\\", "/").strip()
    if p.startswith("./"):
        p = p[2:]
    if p.startswith(DOCS + "/"):
        p = p[len(DOCS) + 1:]
    return p


class Mover:
    def __init__(self, src, dest):
        # src / dest are docs-relative posix paths
        self.src = src.rstrip("/")
        self.dest = dest.rstrip("/")

    def map(self, path):
        """Map an old docs-relative path to its new one (or itself)."""
        if path == self.src:
            return self.dest
        if path.startswith(self.src + "/"):
            return self.dest + path[len(self.src):]
        return path


def split_url(url):
    """Split url into (path, suffix) where suffix is ?query#frag."""
    m = re.match(r'^([^?#]*)(.*)$', url)
    return m.group(1), m.group(2)


def fix_url(url, old_dir, new_dir, mover):
    """Return the rewritten url, or None if it should stay as is."""
    bracketed = url.startswith("<") and url.endswith(">")
    raw = url[1:-1] if bracketed else url
    if not raw or raw.startswith(("#", "/")) or SCHEME_RE.match(raw):
        return None
    path, suffix = split_url(raw)
    if not path:
        return None
    trailing = path.endswith("/")
    target_old = posixpath.normpath(posixpath.join(old_dir, unquote(path)))
    if target_old.startswith("../") or target_old == "..":
        return None  # points outside docs/, not ours
    target_new = mover.map(target_old)
    if target_new == target_old and old_dir == new_dir:
        return None
    new_path = posixpath.relpath(target_new, new_dir or ".")
    if trailing and not new_path.endswith("/"):
        new_path += "/"
    if " " in new_path and not bracketed:
        new_path = new_path.replace(" ", "%20")
    result = new_path + suffix
    if bracketed:
        result = "<" + result + ">"
    return result if result != url else None


def rewrite_text(text, old_dir, new_dir, mover, changes, label):
    out = []
    in_fence = None
    for lineno, line in enumerate(text.splitlines(keepends=True), 1):
        fm = FENCE_RE.match(line)
        if in_fence:
            if fm and fm.group(1) == in_fence:
                in_fence = None
            out.append(line)
            continue
        if fm:
            in_fence = fm.group(1)
            out.append(line)
            continue
        if "--8<--" in line:
            out.append(line)
            continue

        # protect inline code spans
        spans = []

        def stash(m):
            spans.append(m.group(0))
            return f"\x00{len(spans) - 1}\x00"

        work = CODE_SPAN_RE.sub(stash, line)

        def record(old, new):
            changes.append((label, lineno, old, new))

        def inline_sub(m):
            new = fix_url(m.group(2), old_dir, new_dir, mover)
            if new is None:
                return m.group(0)
            record(m.group(2), new)
            return m.group(1) + new + m.group(3)

        def html_sub(m):
            new = fix_url(m.group(3), old_dir, new_dir, mover)
            if new is None:
                return m.group(0)
            record(m.group(3), new)
            return m.group(1) + m.group(2) + new + m.group(4)

        work = INLINE_RE.sub(inline_sub, work)
        work = HTML_RE.sub(html_sub, work)
        rm = REFDEF_RE.match(work)
        if rm:
            new = fix_url(rm.group(2), old_dir, new_dir, mover)
            if new is not None:
                record(rm.group(2), new)
                work = rm.group(1) + new + work[rm.end(2):]
        work = re.sub(r"\x00(\d+)\x00", lambda m: spans[int(m.group(1))], work)
        out.append(work)
    return "".join(out)


# ---------------------------------------------------------------- SUMMARY.md

NAV_LINE_RE = re.compile(r'^(\s*)([*+-])\s+(.*?)\s*$')
NAV_LINK_RE = re.compile(r'^\[(.*)\]\((.*)\)$')


def front_matter_date(path):
    try:
        with open(path, encoding="utf-8") as f:
            head = f.read(2000)
    except OSError:
        return ""
    m = re.match(r'^---\s*\n(.*?)\n---', head, re.S)
    if not m:
        return ""
    d = re.search(r'^date:\s*["\']?([0-9]{4}-[0-9]{2}-[0-9]{2}[^"\'\n]*)', m.group(1), re.M)
    return d.group(1).strip() if d else ""


def parse_nav(lines):
    items = []
    for i, line in enumerate(lines):
        m = NAV_LINE_RE.match(line)
        if not m:
            continue
        indent = len(m.group(1).expandtabs(4))
        text = m.group(3)
        lm = NAV_LINK_RE.match(text)
        items.append({
            "i": i,
            "indent": indent,
            "bullet": m.group(2),
            "lead": m.group(1),
            "title": lm.group(1) if lm else text,
            "link": lm.group(2) if lm else None,
        })
    return items


def children_of(items, idx):
    """Direct-child items of items[idx] (a section header)."""
    base = items[idx]["indent"]
    kids = []
    child_indent = None
    for it in items[idx + 1:]:
        if it["indent"] <= base:
            break
        if child_indent is None:
            child_indent = it["indent"]
        if it["indent"] == child_indent:
            kids.append(it)
    return kids


def nicename(folder):
    return folder.replace("-", " ").replace("_", " ")


def update_nav(nav_path, mover, src_is_dir, label, date_of, changes, warnings):
    with open(nav_path, encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines(keepends=True)
    items = parse_nav(lines)
    moved_line_idx = None

    # 1) rewrite link paths
    for it in items:
        link = it["link"]
        if not link:
            continue
        path, suffix = split_url(link)
        new = mover.map(posixpath.normpath(unquote(path))) if path else path
        if path and new != posixpath.normpath(unquote(path)):
            old_line = lines[it["i"]]
            lines[it["i"]] = old_line.replace(f"]({link})", f"]({new}{suffix})", 1)
            changes.append((NAV, it["i"] + 1, link, new + suffix))
            it["link"] = new + suffix
            if not src_is_dir:
                moved_line_idx = it["i"]

    old_folder = posixpath.dirname(mover.src)
    new_folder = posixpath.dirname(mover.dest)

    # 2) single post moved to another folder: move its nav line
    if not src_is_dir and moved_line_idx is not None and old_folder != new_folder:
        target = None
        for k, it in enumerate(items):
            if it["link"]:
                continue
            kids = children_of(items, k)
            links = [c for c in kids if c["link"] and c["i"] != moved_line_idx]
            if links and all(posixpath.dirname(split_url(c["link"])[0]) == new_folder for c in links):
                target = (k, links)
                break
        if target is None:
            warnings.append(
                f"No nav section in {NAV} holds posts from '{new_folder or '(docs root)'}/'. "
                f"The line was updated in place; move it to the right section by hand."
            )
        else:
            k, links = target
            moved_line = lines[moved_line_idx]
            new_date = date_of(mover.dest)
            insert_at = None
            for c in links:
                c_date = date_of(split_url(c["link"])[0])
                if new_date and c_date and new_date >= c_date:
                    insert_at = c["i"]
                    break
            if insert_at is None:
                # after the last child (and anything nested under it)
                last = links[-1]
                insert_at = last["i"] + 1
                while insert_at < len(lines):
                    m = NAV_LINE_RE.match(lines[insert_at])
                    if not m or len(m.group(1).expandtabs(4)) <= last["indent"]:
                        break
                    insert_at += 1
            # re-indent to match siblings
            body = moved_line.lstrip(" \t")
            new_line = links[0]["lead"] + body
            if not new_line.endswith("\n"):
                new_line += "\n"
            del lines[moved_line_idx]
            if insert_at > moved_line_idx:
                insert_at -= 1
            lines.insert(insert_at, new_line)
            changes.append((NAV, insert_at + 1, f"line moved under '{items[k]['title']}'", ""))
            if not new_date:
                warnings.append("Moved post has no front-matter date; it was placed at the end of its new section.")

    # 3) folder moved: rename its section label
    if src_is_dir:
        old_name = posixpath.basename(mover.src)
        new_name = posixpath.basename(mover.dest)
        items = parse_nav(lines)
        for k, it in enumerate(items):
            if it["link"]:
                continue
            kids = [c for c in children_of(items, k) if c["link"]]
            if kids and all(split_url(c["link"])[0].startswith(mover.dest + "/") for c in kids):
                if label or it["title"] in (old_name, nicename(old_name)):
                    new_title = label or (new_name if it["title"] == old_name else nicename(new_name))
                    if new_title != it["title"]:
                        lines[it["i"]] = lines[it["i"]].replace(it["title"], new_title, 1)
                        changes.append((NAV, it["i"] + 1, f"section '{it['title']}'", f"'{new_title}'"))
                else:
                    warnings.append(
                        f"Nav section '{it['title']}' kept its label. Use --label to rename it."
                    )
                break
        if posixpath.dirname(mover.src) != posixpath.dirname(mover.dest):
            warnings.append(
                "The folder moved to a different parent folder. Its nav section was not moved; "
                f"move that block in {NAV} by hand if you want it nested elsewhere."
            )

    return "".join(lines)


# ---------------------------------------------------------------- main

def in_git(path):
    try:
        r = subprocess.run(["git", "ls-files", "--error-unmatch", path],
                           capture_output=True, text=True)
        return r.returncode == 0
    except FileNotFoundError:
        return False


def do_move(src_fs, dest_fs):
    os.makedirs(os.path.dirname(dest_fs) or ".", exist_ok=True)
    if in_git(src_fs):
        r = subprocess.run(["git", "mv", src_fs, dest_fs], capture_output=True, text=True)
        if r.returncode == 0:
            return
        print(f"note: git mv failed ({r.stderr.strip()}), using a plain move")
    shutil.move(src_fs, dest_fs)


def main():
    ap = argparse.ArgumentParser(description="Move a post or folder inside docs/ and fix links.")
    ap.add_argument("src", help="file or folder inside docs/, e.g. Debian/my-post.md or Kea")
    ap.add_argument("dest", help="new path, or an existing folder to move into (like mv)")
    ap.add_argument("-n", "--dry-run", action="store_true", help="show what would change, write nothing")
    ap.add_argument("--label", help="new nav section label when moving a folder")
    ap.add_argument("--docs", default=DOCS, help="docs folder (default: docs)")
    args = ap.parse_args()

    docs_root = args.docs
    if not os.path.isdir(docs_root):
        die(f"'{docs_root}/' not found. Run this from the repo root.")

    src = rel_to_docs(args.src).rstrip("/")
    dest_raw = rel_to_docs(args.dest)
    src_fs = os.path.join(docs_root, src)
    if not os.path.exists(src_fs):
        die(f"'{src_fs}' does not exist")
    src_is_dir = os.path.isdir(src_fs)
    if src in ("", ".", NAV, "assets") or src.startswith("assets/"):
        die(f"refusing to move '{src}'")

    dest = dest_raw.rstrip("/")
    dest_fs = os.path.join(docs_root, dest) if dest else docs_root
    if dest_raw.endswith("/") or os.path.isdir(dest_fs) or dest == "":
        dest = posixpath.join(dest, posixpath.basename(src)) if dest else posixpath.basename(src)
        dest_fs = os.path.join(docs_root, dest)
    if os.path.exists(dest_fs):
        die(f"'{dest_fs}' already exists")
    if not src_is_dir and not dest.endswith(".md") and src.endswith(".md"):
        die(f"destination '{dest}' should end in .md (or end in / to move into a folder)")
    if src_is_dir and (dest + "/").startswith(src + "/"):
        die("cannot move a folder into itself")

    mover = Mover(src, dest)

    # list every .md under docs, with old and new docs-relative paths
    md_files = sorted(p.relative_to(docs_root).as_posix() for p in Path(docs_root).rglob("*.md"))
    moved_files = [p.relative_to(docs_root).as_posix()
                   for p in (Path(src_fs).rglob("*") if src_is_dir else [Path(src_fs)]) if p.is_file()]
    moved_other = [p for p in moved_files if not p.endswith(".md")]

    changes, warnings, new_texts = [], [], {}
    for rel in md_files:
        if rel == NAV:
            continue
        new_rel = mover.map(rel)
        with open(os.path.join(docs_root, rel), encoding="utf-8") as f:
            text = f.read()
        new_text = rewrite_text(text, posixpath.dirname(rel), posixpath.dirname(new_rel),
                                mover, changes, new_rel)
        if new_text != text:
            new_texts[new_rel] = new_text

    print(f"{'[dry run] ' if args.dry_run else ''}move docs/{src} -> docs/{dest}")
    if not args.dry_run:
        do_move(src_fs, dest_fs)

    def date_of(new_rel):
        # nav paths are already the new ones; in a dry run the file is still at its old spot
        if args.dry_run and (new_rel == dest or new_rel.startswith(dest + "/")):
            new_rel = src + new_rel[len(dest):]
        return front_matter_date(os.path.join(docs_root, new_rel))

    nav_path = os.path.join(docs_root, NAV)
    nav_text = None
    if os.path.exists(nav_path):
        nav_text = update_nav(nav_path, mover, src_is_dir, args.label, date_of, changes, warnings)

    if not args.dry_run:
        for rel, text in new_texts.items():
            with open(os.path.join(docs_root, rel), "w", encoding="utf-8") as f:
                f.write(text)
        if nav_text is not None:
            with open(nav_path, "w", encoding="utf-8") as f:
                f.write(nav_text)

    # report
    if changes:
        print("\nLink changes:")
        for label, lineno, old, new in changes:
            print(f"  docs/{label}:{lineno}  {old}" + (f"  ->  {new}" if new else ""))
    else:
        print("\nNo links needed changing.")
    if moved_other:
        print("\nOther files that moved with it:")
        for p in moved_other:
            print(f"  docs/{p} -> docs/{mover.map(p)}")
    if warnings:
        print("\nCheck by hand:")
        for w in warnings:
            print(f"  - {w}")
    old_url = re.sub(r'(index)?\.md$', '', src) if not src_is_dir else src + "/"
    print(f"\nThe old URL /{old_url.rstrip('/')}/ will stop working. Add a redirect if it was already live.")
    if args.dry_run:
        print("\nDry run: nothing was changed.")


if __name__ == "__main__":
    main()
