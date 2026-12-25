#!/usr/bin/env python3
"""Generate cohesive dark/light SVG components for the GitHub profile README."""

from pathlib import Path
import html
import xml.etree.ElementTree as ET

ASSETS = Path(__file__).resolve().parent.parent / "assets"

MONO = "'JetBrains Mono', 'Fira Code', 'SFMono-Regular', ui-monospace, Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "surface": "#161b22",
        "surface_alt": "#21262d",
        "border": "#30363d",
        "divider": "#21262d",
        "fg": "#f0f6fc",
        "fg_soft": "#c9d1d9",
        "muted": "#8b949e",
        "blue": "#58a6ff",
        "green": "#3fb950",
        "purple": "#a371f7",
        "amber": "#d29922",
        "teal": "#39c5cf",
        "key_bg": "#21262d",
        "key_fg": "#79c0ff",
        "bar_track": "#21262d",
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#f6f8fa",
        "surface_alt": "#eaeef2",
        "border": "#d0d7de",
        "divider": "#e5e9ee",
        "fg": "#1f2328",
        "fg_soft": "#24292f",
        "muted": "#59636e",
        "blue": "#0969da",
        "green": "#1a7f37",
        "purple": "#8250df",
        "amber": "#8a5700",
        "teal": "#0c667e",
        "key_bg": "#eaeef2",
        "key_fg": "#0550ae",
        "bar_track": "#eaeef2",
    },
}


def build_pill(key: str, label: str, width: int, t: dict) -> str:
    label_esc = html.escape(label)
    key_esc = html.escape(key)
    return f'''<svg width="{width}" height="32" viewBox="0 0 {width} 32" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label_esc}">
  <rect x="0.5" y="0.5" width="{width - 1}" height="31" rx="7" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />
  <rect x="6" y="6" width="20" height="20" rx="4" fill="{t["key_bg"]}" stroke="{t["border"]}" stroke-width="0.8" />
  <text x="16" y="19.5" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{t["key_fg"]}">{key_esc}</text>
  <text x="34" y="20" font-family="{MONO}" font-size="12" font-weight="700" fill="{t["fg"]}">{label_esc}</text>
</svg>
'''


def build_craft_bento(mode: str, t: dict) -> str:
    # 2x2 visual engineering focus & stack bento inside 720x176 (tiles: 354x82, 12px gap)
    tiles = [
        {
            "x": 0, "y": 0, "accent": t["blue"],
            "tag": "01 · BACKEND & APIS",
            "headline": "Go · Node · NestJS",
            "desc": "REST, GraphQL, RBAC & microservices",
            # Subtle stacked server icon (top-right corner)
            "icon": f'<rect x="319" y="14" width="18" height="7" rx="2" stroke="{t["blue"]}" stroke-width="1.3" />'
                    f'<rect x="319" y="24" width="18" height="7" rx="2" stroke="{t["blue"]}" stroke-width="1.3" opacity="0.65" />'
                    f'<circle cx="323" cy="17.5" r="1" fill="{t["blue"]}" />'
                    f'<circle cx="323" cy="27.5" r="1" fill="{t["blue"]}" opacity="0.65" />',
            "fill_w": 240,
        },
        {
            "x": 366, "y": 0, "accent": t["teal"],
            "tag": "02 · SYSTEMS & CLI",
            "headline": "C · Rust · FFmpeg",
            "desc": "Single-binary CLIs & low-level tooling",
            # Subtle terminal prompt icon
            "icon": f'<rect x="318" y="14" width="20" height="16" rx="3" stroke="{t["teal"]}" stroke-width="1.3" />'
                    f'<path d="M 323 19.5 L 326.5 22 L 323 24.5" stroke="{t["teal"]}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" />'
                    f'<line x1="329" y1="24.5" x2="334" y2="24.5" stroke="{t["teal"]}" stroke-width="1.4" stroke-linecap="round" />',
            "fill_w": 216,
        },
        {
            "x": 0, "y": 94, "accent": t["purple"],
            "tag": "03 · DATA & EVENTS",
            "headline": "Postgres · Redis · GCP",
            "desc": "MySQL, MongoDB, SQLite & Pub/Sub queues",
            # Subtle database cylinder icon
            "icon": f'<ellipse cx="328" cy="17" rx="8.5" ry="3.2" stroke="{t["purple"]}" stroke-width="1.3" />'
                    f'<path d="M 319.5 17 V 27 C 319.5 28.8 323.3 30.2 328 30.2 C 332.7 30.2 336.5 28.8 336.5 27 V 17" stroke="{t["purple"]}" stroke-width="1.3" />'
                    f'<path d="M 319.5 22 C 319.5 23.8 323.3 25.2 328 25.2 C 332.7 25.2 336.5 23.8 336.5 22" stroke="{t["purple"]}" stroke-width="1.1" opacity="0.65" />',
            "fill_w": 264,
        },
        {
            "x": 366, "y": 94, "accent": t["green"],
            "tag": "04 · WORKSPACE & WEB",
            "headline": "Neovim · React · Docker",
            "desc": "TypeScript, Next.js, tmux, Zsh & Stow",
            # Subtle tmux split-pane icon
            "icon": f'<rect x="318" y="14" width="20" height="16" rx="3" stroke="{t["green"]}" stroke-width="1.3" />'
                    f'<line x1="327" y1="14" x2="327" y2="30" stroke="{t["green"]}" stroke-width="1.2" opacity="0.75" />'
                    f'<line x1="327" y1="22" x2="338" y2="22" stroke="{t["green"]}" stroke-width="1.2" opacity="0.75" />',
            "fill_w": 252,
        },
    ]

    blocks = []
    for idx, tile in enumerate(tiles, 1):
        tx, ty = tile["x"], tile["y"]
        blocks.append(f'''  <g transform="translate({tx}, {ty})">
    <rect x="0.5" y="0.5" width="353" height="81" rx="10" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />
    <rect x="14" y="14" width="3" height="54" rx="1.5" fill="{tile["accent"]}" />
    {tile["icon"]}
    <text x="28" y="24" class="mono tag" fill="{tile["accent"]}">{html.escape(tile["tag"])}</text>
    <text x="28" y="47" class="mono head" fill="{t["fg"]}">{html.escape(tile["headline"])}</text>
    <text x="28" y="65" class="sans desc" fill="{t["muted"]}">{html.escape(tile["desc"])}</text>
    <rect x="28" y="73" width="310" height="2" rx="1" fill="{t["bar_track"]}" />
    <rect x="28" y="73" width="{tile["fill_w"]}" height="2" rx="1" fill="{tile["accent"]}" opacity="0.8" class="bar b{idx}" />
  </g>''')

    return f'''<svg width="720" height="176" viewBox="0 0 720 176" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Engineering focus and stack: Backend and APIs (Go, Node, NestJS), Systems and CLI (C, Rust, FFmpeg), Data and Events (Postgres, Redis, GCP), Workspace and Web (Neovim, React, Docker)">
  <style>
    .mono {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
    .tag  {{ font-size: 10px; font-weight: 700; letter-spacing: 0.7px; }}
    .head {{ font-size: 15px; font-weight: 700; letter-spacing: -0.2px; }}
    .desc {{ font-size: 12px; font-weight: 400; }}

    @keyframes grow {{
      from {{ transform: scaleX(0); opacity: 0.25; }}
      to   {{ transform: scaleX(1); opacity: 0.8; }}
    }}
    .bar {{ transform-box: fill-box; transform-origin: left center; }}
    .b1 {{ animation: grow 0.65s ease-out 0.08s both; }}
    .b2 {{ animation: grow 0.65s ease-out 0.18s both; }}
    .b3 {{ animation: grow 0.65s ease-out 0.28s both; }}
    .b4 {{ animation: grow 0.65s ease-out 0.38s both; }}

    @media (prefers-reduced-motion: reduce) {{
      .b1, .b2, .b3, .b4 {{ animation: none !important; transform: none !important; opacity: 0.8 !important; }}
    }}
  </style>
{chr(10).join(blocks)}
</svg>
'''


def build_repo_card(buf_num: int, name: str, kind: str, line1: str, line2: str, stack: str, lang_color: str, t: dict) -> str:
    return f'''<svg width="354" height="122" viewBox="0 0 354 122" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(name)}: {html.escape(line1)} {html.escape(line2)}">
  <defs>
    <clipPath id="c-clip">
      <rect x="0.5" y="0.5" width="353" height="121" rx="10" />
    </clipPath>
  </defs>
  <g clip-path="url(#c-clip)">
    <rect x="0" y="0" width="354" height="122" fill="{t["bg"]}" />
    <!-- Mini Neovim buffer header -->
    <rect x="0" y="0" width="354" height="30" fill="{t["surface"]}" />
    <line x1="0" y1="30.5" x2="354" y2="30.5" stroke="{t["divider"]}" stroke-width="1" />
    <text x="14" y="19.5" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t["muted"]}">[{buf_num}]</text>
    <text x="42" y="19.5" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{t["fg"]}">{html.escape(name)}</text>
    <text x="340" y="19.5" text-anchor="end" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{lang_color}">{html.escape(kind)}</text>

    <!-- Description lines -->
    <text x="16" y="54" font-family="{SANS}" font-size="12.5" fill="{t["fg_soft"]}">{html.escape(line1)}</text>
    <text x="16" y="73" font-family="{SANS}" font-size="12.5" fill="{t["muted"]}">{html.escape(line2)}</text>

    <!-- Footer stack + subtle arrow -->
    <circle cx="20" cy="101" r="4" fill="{lang_color}" />
    <text x="31" y="105" font-family="{MONO}" font-size="11" fill="{t["muted"]}">{html.escape(stack)}</text>
    <text x="340" y="105" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="700" fill="{t["muted"]}">↗</text>
  </g>
  <rect x="0.5" y="0.5" width="353" height="121" rx="10" fill="none" stroke="{t["border"]}" stroke-width="1" />
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)

    pills = [
        ("resume", "r", "Resume", 94),
        ("linkedin", "l", "LinkedIn", 108),
        ("email", "m", "Email", 86),
    ]

    for mode, t in THEMES.items():
        # Pills
        for slug, key, label, w in pills:
            svg = build_pill(key, label, w, t)
            ET.fromstring(svg)
            (ASSETS / f"pill-{slug}-{mode}.svg").write_text(svg, encoding="utf-8")

        # Engineering Focus & Stack 2x2 bento
        craft_svg = build_craft_bento(mode, t)
        ET.fromstring(craft_svg)
        (ASSETS / f"craft-{mode}.svg").write_text(craft_svg, encoding="utf-8")

        # 4 clickable repo buffer cards
        cards = [
            (
                "clipforge", 1, "clipforge", "CLI · STUDIO",
                "Single-binary video CLI: trim, merge, GIFs,",
                "compress presets, audio, thumbs & web studio.",
                "Go · FFmpeg · SQLite · Docker",
                t["teal"],
            ),
            (
                "dotfiles", 2, "dotfiles", "LINUX ENV",
                "Distro-independent Neovim 0.12+, tmux, Zsh,",
                "Zellij & clangd managed with GNU Stow.",
                "Lua · Neovim · tmux · Zsh",
                t["purple"],
            ),
            (
                "goapp", 3, "go-app", "TEMPLATE",
                "Layered Go REST starter: handlers, services,",
                "middleware chains & PostgreSQL migrations.",
                "Go · PostgreSQL · Makefile",
                t["blue"],
            ),
            (
                "quizdrive", 4, "quiz-drive", "WEB APP",
                "Modular TypeScript car-racing quiz app with",
                "custom Chart.js reporting & CSV export.",
                "TypeScript · Vite · Chart.js",
                t["amber"],
            ),
        ]

        for slug, num, name, kind, l1, l2, stack, color in cards:
            svg = build_repo_card(num, name, kind, l1, l2, stack, color, t)
            ET.fromstring(svg)
            (ASSETS / f"card-{slug}-{mode}.svg").write_text(svg, encoding="utf-8")

    print("Generated all dark/light pills, focus & stack bento, and repo cards!")


if __name__ == "__main__":
    main()
