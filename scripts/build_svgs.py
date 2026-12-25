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


def build_metrics(mode: str, t: dict) -> str:
    # 2x2 bento grid inside 720x172: tiles are 354x80 with 12px gap
    tiles = [
        {
            "x": 0, "y": 0, "accent": t["blue"],
            "tag": "WORKFLOW ENGINE",
            "stat": "40,000+", "unit": "active users",
            "desc": "5-tier approvals · -80% review time",
            "fill_w": 244, "delay": "0.1s",
        },
        {
            "x": 366, "y": 0, "accent": t["green"],
            "tag": "PDF MICROSERVICE",
            "stat": "13,700+", "unit": "docs / month",
            "desc": "Template engine · 15–20s → <5s latency",
            "fill_w": 266, "delay": "0.22s",
        },
        {
            "x": 0, "y": 92, "accent": t["purple"],
            "tag": "PUB/SUB ALERTS",
            "stat": "97%", "unit": "under 3 min",
            "desc": "Event-driven alerts · 50+ target segments",
            "fill_w": 292, "delay": "0.34s",
        },
        {
            "x": 366, "y": 92, "accent": t["amber"],
            "tag": "DATA & SECURITY",
            "stat": "1M+", "unit": "grid records",
            "desc": "RBAC (-75% unauth) · OWASP lab (4.7/5)",
            "fill_w": 254, "delay": "0.46s",
        },
    ]

    blocks = []
    for idx, tile in enumerate(tiles, 1):
        tx, ty = tile["x"], tile["y"]
        blocks.append(f'''  <g transform="translate({tx}, {ty})">
    <rect x="0.5" y="0.5" width="353" height="79" rx="10" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />
    <rect x="14" y="13" width="3" height="54" rx="1.5" fill="{tile["accent"]}" />
    <text x="28" y="23" class="mono tag" fill="{t["muted"]}">{html.escape(tile["tag"])}</text>
    <text x="28" y="47" class="sans stat" fill="{t["fg"]}">{html.escape(tile["stat"])}<tspan class="mono unit" fill="{tile["accent"]}">  {html.escape(tile["unit"])}</tspan></text>
    <text x="28" y="64" class="sans desc" fill="{t["muted"]}">{html.escape(tile["desc"])}</text>
    <rect x="28" y="71" width="308" height="2.5" rx="1.25" fill="{t["bar_track"]}" />
    <rect x="28" y="71" width="{tile["fill_w"]}" height="2.5" rx="1.25" fill="{tile["accent"]}" opacity="0.85" class="bar b{idx}" />
  </g>''')

    return f'''<svg width="720" height="172" viewBox="0 0 720 172" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Production engineering metrics: 40,000+ users, 13,700+ monthly PDFs under 5s, 97% Pub/Sub delivery under 3 minutes, and 1M+ row grids with RBAC security">
  <style>
    .mono {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
    .tag  {{ font-size: 10px; font-weight: 700; letter-spacing: 0.7px; }}
    .stat {{ font-size: 21px; font-weight: 700; letter-spacing: -0.4px; }}
    .unit {{ font-size: 11.5px; font-weight: 700; letter-spacing: 0; }}
    .desc {{ font-size: 11.5px; font-weight: 400; }}

    @keyframes grow {{
      from {{ transform: scaleX(0); opacity: 0.3; }}
      to   {{ transform: scaleX(1); opacity: 0.85; }}
    }}
    .bar {{ transform-box: fill-box; transform-origin: left center; }}
    .b1 {{ animation: grow 0.7s ease-out 0.1s both; }}
    .b2 {{ animation: grow 0.7s ease-out 0.22s both; }}
    .b3 {{ animation: grow 0.7s ease-out 0.34s both; }}
    .b4 {{ animation: grow 0.7s ease-out 0.46s both; }}

    @media (prefers-reduced-motion: reduce) {{
      .b1, .b2, .b3, .b4 {{ animation: none !important; transform: none !important; opacity: 0.85 !important; }}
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

        # Metrics 2x2 bento
        metrics_svg = build_metrics(mode, t)
        ET.fromstring(metrics_svg)
        (ASSETS / f"metrics-{mode}.svg").write_text(metrics_svg, encoding="utf-8")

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

    print("Generated all dark/light pills, telemetry bento, and repo cards!")


if __name__ == "__main__":
    main()
