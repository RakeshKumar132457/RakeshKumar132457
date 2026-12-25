#!/usr/bin/env python3
"""Rotate the live GitHub profile README & assets across 8 self-contained dark/light themes."""

from __future__ import annotations

import argparse
import html
import json
import os
import random
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEMES_DIR = ROOT / "themes"
ASSETS_DIR = ROOT / "assets"
README_PATH = ROOT / "README.md"
STATE_PATH = ROOT / ".theme-state"

# Allow importing theme modules directly from themes/
sys.path.insert(0, str(THEMES_DIR))

from common import PROFILE, StyleSpec, build_readme_markdown  # noqa: E402
import style_bento  # noqa: E402
import style_blueprint  # noqa: E402
import style_neobrutal  # noqa: E402
import style_neovim  # noqa: E402
import style_pcb  # noqa: E402
import style_retro_crt  # noqa: E402
import style_swiss  # noqa: E402
import style_zen_ink  # noqa: E402

ROTATION_ORDER = [
    style_bento,
    style_swiss,
    style_retro_crt,
    style_blueprint,
    style_zen_ink,
    style_pcb,
    style_neobrutal,
    style_neovim,
]

BY_ID = {mod.SPEC.id: mod for mod in ROTATION_ORDER}
ORDER_IDS = [mod.SPEC.id for mod in ROTATION_ORDER]


def read_current_theme() -> str:
    if STATE_PATH.exists():
        val = STATE_PATH.read_text(encoding="utf-8").strip()
        if val in BY_ID:
            return val
    return ""


def pick_theme(choice: str) -> str:
    choice = choice.strip().lower()
    current = read_current_theme()

    if choice == "next":
        if current in ORDER_IDS:
            idx = (ORDER_IDS.index(current) + 1) % len(ORDER_IDS)
            return ORDER_IDS[idx]
        return ORDER_IDS[0]

    if choice == "random":
        pool = [tid for tid in ORDER_IDS if tid != current] or ORDER_IDS
        return random.choice(pool)

    if choice in BY_ID:
        return choice

    raise SystemExit(f"Unknown theme {choice!r}. Valid choices: next, random, {', '.join(ORDER_IDS)}")


def fetch_latest_repo(username: str) -> str | None:
    """Best-effort fetch of most recently pushed public non-fork repo (excluding profile repo)."""
    url = f"https://api.github.com/users/{username}/repos?sort=pushed&per_page=15&type=owner"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "rakesh-profile-theme-rotator",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=10) as resp:
            repos = json.loads(resp.read().decode("utf-8"))
        for repo in repos:
            name = repo.get("name", "")
            if not name or repo.get("fork") or repo.get("archived"):
                continue
            if name.lower() == username.lower():
                continue
            return name[:17] + "…" if len(name) > 18 else name
    except Exception:
        return None
    return None


def apply_theme(theme_id: str, live_repo_lookup: bool = True) -> StyleSpec:
    mod = BY_ID[theme_id]
    spec: StyleSpec = mod.SPEC

    latest_repo: str | None = None
    if live_repo_lookup and theme_id == "neovim-pro":
        latest_repo = fetch_latest_repo(PROFILE["handle"])

    rendered: dict[str, str] = {}
    for mode in ("dark", "light"):
        svgs: dict[str, str] = mod.build_all(mode)
        for part_name, svg_text in svgs.items():
            if latest_repo and part_name == "hero":
                svg_text = re.sub(
                    r"latest:\s*[^│<]+",
                    f"latest: {html.escape(latest_repo)} ",
                    svg_text,
                    count=1,
                )
            # Validate XML strictly before touching disk
            ET.fromstring(svg_text)
            rendered[f"{part_name}-{mode}.svg"] = svg_text

    readme_md = build_readme_markdown(spec, asset_prefix="./assets")

    # Replace assets cleanly with zero stale SVGs from previous themes
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for old_svg in ASSETS_DIR.glob("*.svg"):
        old_svg.unlink()

    for filename, svg_text in rendered.items():
        (ASSETS_DIR / filename).write_text(svg_text, encoding="utf-8")

    README_PATH.write_text(readme_md.rstrip() + "\n", encoding="utf-8")
    STATE_PATH.write_text(theme_id + "\n", encoding="utf-8")
    return spec


def main() -> int:
    parser = argparse.ArgumentParser(description="Rotate GitHub profile theme.")
    parser.add_argument(
        "--theme",
        default="next",
        help=f"Theme to apply: next, random, or one of: {', '.join(ORDER_IDS)}",
    )
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Skip optional GitHub API latest-repo lookup.",
    )
    args = parser.parse_args()

    target = pick_theme(args.theme)
    spec = apply_theme(target, live_repo_lookup=not args.offline)
    idx = ORDER_IDS.index(spec.id) + 1
    print(f"Applied theme {idx}/{len(ORDER_IDS)}: {spec.id} ({spec.name})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
