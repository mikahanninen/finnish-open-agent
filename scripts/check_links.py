#!/usr/bin/env python3
"""Check that every directory entry still points at something alive.

A directory is only as good as its oldest entry, so this is meant to run on a
schedule (see .github/workflows/links.yml) and by hand before a review round.
For each external entry in ecosystem/registry.yaml it reports:

  error    the link is dead, the GitHub repository is archived, or it has moved
           to another owner/name (update the entry)
  warning  the repository has had no push for --stale-months months, or the
           site refused an automated request (look at it by hand)

With GITHUB_TOKEN set, GitHub repositories are read through the API (archived
flag, new name, last push). Without it, only "responds / moved" is checked.

Usage:
    python scripts/check_links.py
    python scripts/check_links.py --stale-months 18
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import render_catalog as rc  # noqa: E402

USER_AGENT = "finnish-open-agent-link-check (+https://github.com/mikahanninen/finnish-open-agent)"
GITHUB_REPO = re.compile(r"^https://github\.com/([^/]+)/([^/#?]+?)(?:\.git)?/?$")
REFUSED = {401, 403, 429}  # the site is there but will not talk to a script
TIMEOUT = 20


def github_repo(url: str) -> tuple[str, str] | None:
    """('owner', 'repo') for a plain GitHub repository URL, else None."""
    match = GITHUB_REPO.match(url or "")
    return (match.group(1), match.group(2)) if match else None


def _open(url: str, headers: dict | None = None):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **(headers or {})})
    return urllib.request.urlopen(request, timeout=TIMEOUT)  # noqa: S310 (https URLs from the registry)


def check_url(url: str) -> tuple[str, str] | None:
    """('error' | 'warning', message) for a problem, None when the URL answers."""
    try:
        with _open(url) as response:
            final = response.geturl()
    except urllib.error.HTTPError as exc:
        target = exc.headers.get("Location") if exc.code in (307, 308) else None
        if target and target != url:
            # Python before 3.11 does not follow a permanent redirect by itself.
            return check_url(urllib.parse.urljoin(url, target))
        if exc.code in REFUSED:
            return ("warning", f"{url} answered {exc.code} to an automated request")
        return ("error", f"{url} answered {exc.code}")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return ("error", f"{url} could not be reached ({exc})")
    before, after = github_repo(url), github_repo(final)
    if before and after and tuple(map(str.lower, before)) != tuple(map(str.lower, after)):
        return ("error", f"{url} has moved to {final}")
    return None


def check_github(owner: str, repo: str, token: str, stale_months: int) -> tuple[str, str] | None:
    url = f"https://github.com/{owner}/{repo}"
    headers = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"}
    try:
        with _open(f"https://api.github.com/repos/{owner}/{repo}", headers) as response:
            info = json.load(response)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return ("error", f"{url} no longer exists")
        return ("warning", f"{url}: GitHub API answered {exc.code}")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return ("warning", f"{url}: GitHub API could not be reached ({exc})")
    if info.get("archived"):
        return ("error", f"{url} is archived")
    if info.get("full_name", "").lower() != f"{owner}/{repo}".lower():
        return ("error", f"{url} has moved to https://github.com/{info['full_name']}")
    pushed = info.get("pushed_at")
    if pushed:
        age = dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(pushed.replace("Z", "+00:00"))
        if age.days > stale_months * 30:
            return ("warning", f"{url} has had no push since {pushed[:10]}")
    return None


def check_entry(entry: dict, token: str, stale_months: int) -> list[tuple[str, str, str]]:
    problems = []
    for url in dict.fromkeys(u for u in (entry.get("repo"), entry.get("homepage")) if u):
        repo = github_repo(url)
        if repo and token:
            result = check_github(*repo, token, stale_months)
        else:
            result = check_url(url)
        if result:
            problems.append((result[0], entry["id"], result[1]))
    return problems


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--stale-months", type=int, default=12)
    args = parser.parse_args()

    token = os.environ.get("GITHUB_TOKEN", "")
    entries = [e for e in rc.load_registry()["entries"] if not e.get("first_party")]
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = pool.map(lambda e: check_entry(e, token, args.stale_months), entries)
    problems = [p for group in results for p in group]

    for level in ("error", "warning"):
        for found_level, entry_id, message in problems:
            if found_level == level:
                print(f"{level.upper():8}[{entry_id}] {message}")
    errors = sum(1 for p in problems if p[0] == "error")
    warnings = len(problems) - errors
    mode = "GitHub API" if token else "plain requests (set GITHUB_TOKEN to see archived repositories)"
    print(f"Checked {len(entries)} entries via {mode}: {errors} errors, {warnings} warnings.")
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
