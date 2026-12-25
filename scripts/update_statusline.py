#!/usr/bin/env python3
"""Update the Lualine `latest: <repo>` statusline inside assets/workspace-{dark,light}.svg."""

import argparse
import html
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SVG_FILES = [ROOT / "assets" / "workspace-dark.svg", ROOT / "assets" / "workspace-light.svg"]
DEFAULT_USER = "RakeshKumar132457"
MAX_REPO_LEN = 18

STATUSLINE_RE = re.compile(
    r'(<text\s+id="statusline-meta"[^>]*>)(.*?)(</text>)',
    re.DOTALL,
)


def fetch_latest_repo(username: str) -> str:
    url = f"https://api.github.com/users/{username}/repos?sort=pushed&per_page=15&type=owner"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "rakesh-profile-statusline-updater",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        repos = json.loads(resp.read().decode("utf-8"))

    for repo in repos:
        name = repo.get("name", "")
        if not name or repo.get("fork") or repo.get("archived"):
            continue
        if name.lower() == username.lower():
            continue
        return name

    return "clipforge"


def format_statusline(repo_name: str) -> str:
    clean = repo_name.strip()
    if len(clean) > MAX_REPO_LEN:
        clean = clean[: MAX_REPO_LEN - 1] + "…"
    return f"latest: {html.escape(clean)}  │  go  │  10:2"


def update_svgs(repo_name: str) -> bool:
    new_text = format_statusline(repo_name)
    changed = False

    for svg_path in SVG_FILES:
        original = svg_path.read_text(encoding="utf-8")
        updated, count = STATUSLINE_RE.subn(rf"\g<1>{new_text}\g<3>", original, count=1)
        if count != 1:
            raise RuntimeError(f"Could not locate id='statusline-meta' in {svg_path}")

        # Verify updated SVG remains valid XML before writing
        ET.fromstring(updated)

        if updated != original:
            svg_path.write_text(updated, encoding="utf-8")
            changed = True

    return changed


def main() -> int:
    parser = argparse.ArgumentParser(description="Refresh Neovim statusline SVG with latest pushed repo.")
    parser.add_argument("--user", default=DEFAULT_USER, help="GitHub username")
    parser.add_argument("--repo", default="", help="Override repo name (skips API call)")
    args = parser.parse_args()

    repo_name = args.repo.strip() or fetch_latest_repo(args.user)
    changed = update_svgs(repo_name)
    state = "updated" if changed else "unchanged"
    print(f"Statusline {state}: latest: {repo_name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
