---
title: "Draw On Gnome!"
date: 2026-06-15
---

# Draw On Gnome!

Draw On Gnome is the GNOME extension that can be used to draw on, and annotate your screen. I use it frequently for training, brainstorming, planning, and more.   
I'm happy to be able to give back to the Linux and GNOME community by maintaining this extension. Check it out!

Link and Stats:

<!-- 
  Draw On Gnome — GitHub Repo Stats Widget
  ==========================================
  Paste this whole block into a Ghost "HTML" card, placed wherever
  you want the stats to appear (e.g. top of a page or post).

  It fetches live data from the GitHub API on page load:
    - Repo name + owner
    - Latest release tag (version)
    - Star count
    - Fork count

  No API key needed for public repos (60 unauthenticated requests/hour
  per IP is plenty for a low-traffic doc page).
-->
<div id="dog-repo-card" class="dog-repo-card">
  <a href="https://github.com/daveprowse/Draw-On-Gnome" target="_blank" rel="noopener" class="dog-repo-link">
    <svg class="dog-repo-icon" viewBox="0 0 16 16" width="20" height="20" aria-hidden="true">
      <path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38
        0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01
        1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95
        0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0
        1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15
        0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013
        8.013 0 0 0 16 8c0-4.42-3.58-8-8-8z"/>
    </svg>
    <span class="dog-repo-name">daveprowse/Draw-On-Gnome</span>
  </a>

  <div class="dog-repo-stats">
    <span class="dog-stat dog-stat-version" title="Latest release">
      <svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true">
        <path fill="currentColor" d="M2.5 7.775V2.75a.25.25 0 0 1 .25-.25h5.025a.25.25 0 0 1 .177.073l6.25 6.25a.25.25
          0 0 1 0 .354l-5.025 5.025a.25.25 0 0 1-.354 0l-6.25-6.25a.25.25 0 0 1-.073-.177Zm-1.5 0V2.75C1
          1.784 1.784 1 2.75 1h5.025c.464 0 .91.184 1.238.513l6.25 6.25a1.75 1.75 0 0 1 0 2.474l-5.026
          5.026a1.75 1.75 0 0 1-2.474 0l-6.25-6.25A1.752 1.752 0 0 1 1 7.775ZM5 5a1 1 0 1 0 0 2 1 1 0 0 0 0-2Z"/>
      </svg>
      <span class="dog-stat-value" data-field="version">…</span>
    </span>

    <span class="dog-stat dog-stat-stars" title="Stars">
      <svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true">
        <path fill="currentColor" d="M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046
          2.97.719 4.192a.75.75 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818
          6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25Z"/>
      </svg>
      <span class="dog-stat-value" data-field="stars">…</span>
    </span>

    <span class="dog-stat dog-stat-forks" title="Forks">
      <svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true">
        <path fill="currentColor" d="M5 5.372v.878c0 .414.336.75.75.75h3.5a.75.75 0 0 0 .75-.75v-.878a2.25 2.25 0
          1 1 1.5 0v.878a2.25 2.25 0 0 1-2.25 2.25h-1v2.128a2.251 2.251 0 1 1-1.5 0V8.5h-1A2.25 2.25 0 0 1 3.5
          6.25v-.878a2.25 2.25 0 1 1 1.5 0ZM5 3.25a.75.75 0 1 0-1.5 0 .75.75 0 0 0 1.5 0Zm6.75.75a.75.75 0
          1 0 0-1.5.75.75 0 0 0 0 1.5Zm-3 8.75a.75.75 0 1 0-1.5 0 .75.75 0 0 0 1.5 0Z"/>
      </svg>
      <span class="dog-stat-value" data-field="forks">…</span>
    </span>
  </div>
</div>

<style>
  .dog-repo-card {
    --dog-border: rgba(110, 118, 129, 0.25);
    --dog-text: inherit;
    --dog-muted: #6e7681;
    --dog-accent: #cc6b49; /* pencil-orange — nods to D.O.G.'s drawing tools */

    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.75rem 1.25rem;
    padding: 0.65rem 1rem;
    border: 1px solid var(--dog-border);
    border-radius: 8px;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
    font-size: 0.875rem;
    line-height: 1.2;
    width: fit-content;
    max-width: 100%;
    box-sizing: border-box;
    margin-left: auto;
    margin-right: auto;
  }

  .dog-repo-link {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    color: var(--dog-text);
    text-decoration: none;
    font-weight: 600;
    min-width: 0;
  }

  .dog-repo-link:hover .dog-repo-name {
    text-decoration: underline;
    color: var(--dog-accent);
  }

  .dog-repo-icon {
    flex-shrink: 0;
    opacity: 0.85;
  }

  .dog-repo-name {
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }

  .dog-repo-stats {
    display: flex;
    align-items: center;
    gap: 1rem;
    flex-wrap: wrap;
  }

  .dog-stat {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    color: var(--dog-muted);
    white-space: nowrap;
  }

  .dog-stat svg {
    flex-shrink: 0;
    opacity: 0.8;
  }

  .dog-stat-value {
    font-weight: 600;
    color: var(--dog-text);
    font-variant-numeric: tabular-nums;
  }

  .dog-stat-version .dog-stat-value {
    color: var(--dog-accent);
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 0.8rem;
  }

  @media (max-width: 420px) {
    .dog-repo-card {
      flex-direction: column;
      align-items: flex-start;
    }
  }
</style>

<script>
(function () {
  var REPO = 'daveprowse/Draw-On-Gnome';
  var card = document.getElementById('dog-repo-card');
  if (!card) return;

  function setField(field, value) {
    var el = card.querySelector('[data-field="' + field + '"]');
    if (el) el.textContent = value;
  }

  function formatCount(n) {
    if (n >= 1000) return (n / 1000).toFixed(1).replace(/\.0$/, '') + 'k';
    return String(n);
  }

  // Repo stats: stars + forks
  fetch('https://api.github.com/repos/' + REPO)
    .then(function (r) { return r.ok ? r.json() : Promise.reject(r.status); })
    .then(function (data) {
      setField('stars', formatCount(data.stargazers_count));
      setField('forks', formatCount(data.forks_count));
    })
    .catch(function () {
      setField('stars', '–');
      setField('forks', '–');
    });

  // Latest release tag (version)
  fetch('https://api.github.com/repos/' + REPO + '/releases/latest')
    .then(function (r) { return r.ok ? r.json() : Promise.reject(r.status); })
    .then(function (data) {
      setField('version', data.tag_name || '–');
    })
    .catch(function () {
      setField('version', '–');
    });
})();
</script>

## ENJOY!
