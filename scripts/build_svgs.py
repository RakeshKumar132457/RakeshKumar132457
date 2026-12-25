#!/usr/bin/env python3
"""Generate the unified 800px Neovim+tmux workspace, keycap pills, and flush 395px repo cards."""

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
        "dim": "#484f58",
        "blue": "#58a6ff",
        "blue_soft": "#79c0ff",
        "str": "#a5d6ff",
        "kw": "#ff7b72",
        "ty": "#ffa657",
        "green": "#3fb950",
        "green_hi": "#7ee787",
        "purple": "#a371f7",
        "amber": "#d29922",
        "teal": "#39c5cf",
        "pill_text_on_blue": "#0d1117",
        "key_bg": "#21262d",
        "key_fg": "#79c0ff",
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#f6f8fa",
        "surface_alt": "#eaeef2",
        "border": "#d0d7de",
        "divider": "#d8dee4",
        "fg": "#1f2328",
        "fg_soft": "#24292f",
        "muted": "#59636e",
        "dim": "#6e7781",
        "blue": "#0969da",
        "blue_soft": "#0550ae",
        "str": "#0a3069",
        "kw": "#cf222e",
        "ty": "#953800",
        "green": "#1a7f37",
        "green_hi": "#116329",
        "purple": "#8250df",
        "amber": "#8a5700",
        "teal": "#0c667e",
        "pill_text_on_blue": "#ffffff",
        "key_bg": "#eaeef2",
        "key_fg": "#0550ae",
    },
}


def build_workspace(mode: str, t: dict, latest_repo: str = "clipforge") -> str:
    return f'''<svg width="800" height="356" viewBox="0 0 800 356" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rakesh Kumar's Neovim and tmux workspace showing Go engineer profile, tech stack health check, and backend pipeline">
  <style>
    .mono {{ font-family: {MONO}; }}
    .code {{ font-size: 13px; }}
    .ln   {{ font-size: 12px; fill: {t["dim"]}; }}
    .ln-a {{ font-size: 12px; fill: {t["fg"]}; font-weight: 700; }}
    .bar  {{ font-size: 11.5px; }}
    .chk  {{ font-size: 11.2px; }}
    .node {{ font-size: 10.5px; font-weight: 700; letter-spacing: 0.3px; }}

    .kw   {{ fill: {t["kw"]}; }}
    .ty   {{ fill: {t["ty"]}; }}
    .id   {{ fill: {t["fg"]}; }}
    .fld  {{ fill: {t["blue_soft"]}; }}
    .str  {{ fill: {t["str"]}; }}
    .cmt  {{ fill: {t["muted"]}; font-style: italic; }}
    .punc {{ fill: {t["muted"]}; }}
    .hl   {{ fill: {t["green_hi"]}; }}

    @keyframes blink {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @keyframes reveal {{
      from {{ opacity: 0; }}
      to   {{ opacity: 1; }}
    }}
    @keyframes hop {{
      0%   {{ transform: translateX(0px); opacity: 0; }}
      15%  {{ opacity: 1; }}
      85%  {{ opacity: 1; }}
      100% {{ transform: translateX(32px); opacity: 0; }}
    }}

    .cursor   {{ animation: blink 1.05s step-end infinite; }}
    .live-dot {{ animation: pulse 2.6s ease-in-out infinite; }}
    .p1       {{ animation: hop 2.6s linear 0s infinite; }}
    .p2       {{ animation: hop 2.6s linear 1.3s infinite; }}

    .r1 {{ animation: reveal 0.22s ease-out 0.05s both; }}
    .r2 {{ animation: reveal 0.22s ease-out 0.14s both; }}
    .r3 {{ animation: reveal 0.22s ease-out 0.23s both; }}
    .r4 {{ animation: reveal 0.22s ease-out 0.32s both; }}
    .r5 {{ animation: reveal 0.22s ease-out 0.41s both; }}
    .r6 {{ animation: reveal 0.22s ease-out 0.50s both; }}

    @media (prefers-reduced-motion: reduce) {{
      .cursor, .live-dot, .p1, .p2, .r1, .r2, .r3, .r4, .r5, .r6 {{
        animation: none !important;
        opacity: 1 !important;
      }}
      .p1, .p2 {{ transform: translateX(16px) !important; }}
    }}
  </style>

  <defs>
    <clipPath id="ws-clip">
      <rect x="0.5" y="0.5" width="799" height="355" rx="12" />
    </clipPath>
    <linearGradient id="ws-accent" x1="0" y1="0" x2="800" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t["blue"]}" />
      <stop offset="50%" stop-color="{t["purple"]}" />
      <stop offset="100%" stop-color="{t["green"]}" />
    </linearGradient>
  </defs>

  <g clip-path="url(#ws-clip)">
    <!-- Base canvas -->
    <rect x="0" y="0" width="800" height="356" fill="{t["bg"]}" />
    <rect x="0" y="0" width="800" height="2" fill="url(#ws-accent)" opacity="0.9" />

    <!-- Top tmux bar -->
    <rect x="0" y="2" width="800" height="32" fill="{t["surface"]}" />
    <line x1="0" y1="34.5" x2="800" y2="34.5" stroke="{t["divider"]}" stroke-width="1" />

    <rect x="12" y="7" width="112" height="22" rx="5" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1" />
    <text x="22" y="22" class="mono bar" fill="{t["blue"]}" font-weight="700">0:</text>
    <text x="37" y="22" class="mono bar" fill="{t["fg"]}" font-weight="700">rakesh.go*</text>
    <text x="140" y="22" class="mono bar" fill="{t["muted"]}">1:clipforge</text>
    <text x="234" y="22" class="mono bar" fill="{t["muted"]}">2:zsh</text>

    <circle cx="654" cy="18" r="3.5" fill="{t["green"]}" class="live-dot" />
    <text x="784" y="22" text-anchor="end" class="mono bar" fill="{t["muted"]}">nvim 0.12 · linux</text>

    <!-- Main vertical & right-horizontal tmux pane splits -->
    <line x1="464.5" y1="35" x2="464.5" y2="322" stroke="{t["divider"]}" stroke-width="1" />
    <line x1="465" y1="216.5" x2="800" y2="216.5" stroke="{t["divider"]}" stroke-width="1" />

    <!-- ==================== LEFT PANE: rakesh.go ==================== -->
    <!-- Cursorline on line 10 (baseline y=270) -->
    <rect x="0" y="255" width="464" height="23" fill="{t["surface"]}" opacity="0.85" />
    <!-- Git gutter bar on struct fields (lines 5-9: y=155..247) -->
    <rect x="13" y="140" width="2.5" height="112" rx="1.25" fill="{t["green"]}" opacity="0.85" />
    <!-- Line-number gutter divider -->
    <line x1="50.5" y1="35" x2="50.5" y2="322" stroke="{t["divider"]}" stroke-width="1" />

    <!-- Line numbers (uniform 23px pitch) -->
    <text x="39" y="63"  text-anchor="end" class="mono ln">1</text>
    <text x="39" y="86"  text-anchor="end" class="mono ln">2</text>
    <text x="39" y="109" text-anchor="end" class="mono ln">3</text>
    <text x="39" y="132" text-anchor="end" class="mono ln">4</text>
    <text x="39" y="155" text-anchor="end" class="mono ln">5</text>
    <text x="39" y="178" text-anchor="end" class="mono ln">6</text>
    <text x="39" y="201" text-anchor="end" class="mono ln">7</text>
    <text x="39" y="224" text-anchor="end" class="mono ln">8</text>
    <text x="39" y="247" text-anchor="end" class="mono ln">9</text>
    <text x="39" y="270" text-anchor="end" class="mono ln-a">10</text>
    <text x="39" y="293" text-anchor="end" class="mono ln">~</text>

    <!-- Go buffer code (values aligned at x=166) -->
    <text x="64" y="63" class="mono code r1"><tspan class="kw">package</tspan><tspan class="id"> rakesh</tspan></text>

    <text x="64" y="109" class="mono code cmt r1">// Full-Stack &amp; Backend Systems Engineer</text>

    <text x="64" y="132" class="mono code r2"><tspan class="kw">var</tspan><tspan class="id"> Me </tspan><tspan class="punc">=</tspan><tspan class="ty"> Engineer</tspan><tspan class="punc">{{</tspan></text>

    <g class="r2">
      <text x="88"  y="155" class="mono code fld">Focus:</text>
      <text x="166" y="155" class="mono code"><tspan class="hl">"APIs · Queues · CLI Tools"</tspan><tspan class="punc">,</tspan></text>
    </g>

    <g class="r3">
      <text x="88"  y="178" class="mono code fld">Craft:</text>
      <text x="166" y="178" class="mono code"><tspan class="str">"Fast local tools, clean code"</tspan><tspan class="punc">,</tspan></text>
    </g>

    <g class="r4">
      <text x="88"  y="201" class="mono code fld">Shipping:</text>
      <text x="166" y="201" class="mono code"><tspan class="str">"clipforge (Go + FFmpeg CLI)"</tspan><tspan class="punc">,</tspan></text>
    </g>

    <g class="r5">
      <text x="88"  y="224" class="mono code fld">Editor:</text>
      <text x="166" y="224" class="mono code"><tspan class="str">"Neovim 0.12 · tmux · zsh"</tspan><tspan class="punc">,</tspan></text>
    </g>

    <g class="r5">
      <text x="88"  y="247" class="mono code fld">Setup:</text>
      <text x="166" y="247" class="mono code"><tspan class="str">"GNU Stow · Linux workstation"</tspan><tspan class="punc">,</tspan></text>
    </g>

    <text x="64" y="270" class="mono code punc r6">}}</text>
    <rect x="75" y="257" width="8" height="15" rx="1" fill="{t["blue"]}" class="cursor" />

    <!-- ==================== TOP-RIGHT PANE: :checkhealth ==================== -->
    <rect x="465" y="35" width="335" height="27" fill="{t["surface"]}" opacity="0.55" />
    <line x1="465" y1="62.5" x2="800" y2="62.5" stroke="{t["divider"]}" stroke-width="1" />
    <text x="480" y="52.5" class="mono bar" fill="{t["fg"]}" font-weight="700">:checkhealth</text>
    <text x="784" y="52.5" text-anchor="end" class="mono bar" fill="{t["green_hi"]}" font-weight="700">OK</text>

    <g class="r2">
      <text x="480" y="88"  class="mono chk" fill="{t["green_hi"]}" font-weight="700">✓</text>
      <text x="495" y="88"  class="mono chk" fill="{t["blue_soft"]}" font-weight="700">lang</text>
      <text x="542" y="88"  class="mono chk" fill="{t["fg_soft"]}">Go · TS · JS · C · Rust · SQL</text>
    </g>

    <g class="r3">
      <text x="480" y="114" class="mono chk" fill="{t["green_hi"]}" font-weight="700">✓</text>
      <text x="495" y="114" class="mono chk" fill="{t["blue_soft"]}" font-weight="700">api</text>
      <text x="542" y="114" class="mono chk" fill="{t["fg_soft"]}">Node · NestJS · Express · GQL</text>
    </g>

    <g class="r4">
      <text x="480" y="140" class="mono chk" fill="{t["green_hi"]}" font-weight="700">✓</text>
      <text x="495" y="140" class="mono chk" fill="{t["blue_soft"]}" font-weight="700">web</text>
      <text x="542" y="140" class="mono chk" fill="{t["fg_soft"]}">React · Next.js · Vite · CSS</text>
    </g>

    <g class="r5">
      <text x="480" y="166" class="mono chk" fill="{t["green_hi"]}" font-weight="700">✓</text>
      <text x="495" y="166" class="mono chk" fill="{t["blue_soft"]}" font-weight="700">data</text>
      <text x="542" y="166" class="mono chk" fill="{t["fg_soft"]}">Postgres · MySQL · Mongo · Redis</text>
    </g>

    <g class="r6">
      <text x="480" y="192" class="mono chk" fill="{t["green_hi"]}" font-weight="700">✓</text>
      <text x="495" y="192" class="mono chk" fill="{t["blue_soft"]}" font-weight="700">ops</text>
      <text x="542" y="192" class="mono chk" fill="{t["fg_soft"]}">Docker · GCP · AWS · Linux · Git</text>
    </g>

    <!-- ==================== BOTTOM-RIGHT PANE: PIPELINE ==================== -->
    <text x="480" y="237" class="mono bar" fill="{t["muted"]}" font-weight="700">architecture</text>
    <text x="784" y="237" text-anchor="end" class="mono bar" fill="{t["green_hi"]}">● flow</text>

    <!-- Wires (38px each: 556..594 and 670..708) -->
    <line x1="556" y1="270" x2="594" y2="270" stroke="{t["border"]}" stroke-width="1.25" stroke-dasharray="3 3" />
    <line x1="670" y1="270" x2="708" y2="270" stroke="{t["border"]}" stroke-width="1.25" stroke-dasharray="3 3" />
    <path d="M 587 266.5 L 591.5 270 L 587 273.5" stroke="{t["muted"]}" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" />
    <path d="M 701 266.5 L 705.5 270 L 701 273.5" stroke="{t["muted"]}" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" />

    <!-- Animated packets -->
    <g class="p1">
      <circle cx="559" cy="270" r="5" fill="{t["blue"]}" opacity="0.22" />
      <circle cx="559" cy="270" r="2.4" fill="{t["blue"]}" />
    </g>
    <g class="p2">
      <circle cx="673" cy="270" r="5" fill="{t["purple"]}" opacity="0.22" />
      <circle cx="673" cy="270" r="2.4" fill="{t["purple"]}" />
    </g>

    <!-- 3 mini nodes (76px wide each: 480..556, 594..670, 708..784) -->
    <rect x="480" y="255" width="76" height="30" rx="6" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />
    <text x="518" y="274" text-anchor="middle" class="mono node" fill="{t["blue_soft"]}">API/GQL</text>

    <rect x="594" y="255" width="76" height="30" rx="6" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />
    <text x="632" y="274" text-anchor="middle" class="mono node" fill="{t["purple"]}">PUB/SUB</text>

    <rect x="708" y="255" width="76" height="30" rx="6" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />
    <text x="746" y="274" text-anchor="middle" class="mono node" fill="{t["green_hi"]}">STORAGE</text>

    <text x="632" y="305" text-anchor="middle" class="mono" font-size="10.5" fill="{t["muted"]}">REST · RBAC · Async Queues · SQL &amp; Cache</text>

    <!-- ==================== BOTTOM LUALINE STATUSBAR ==================== -->
    <rect x="0" y="322" width="800" height="34" fill="{t["surface"]}" />
    <line x1="0" y1="322.5" x2="800" y2="322.5" stroke="{t["divider"]}" stroke-width="1" />

    <rect x="12" y="329" width="60" height="20" rx="4" fill="{t["blue"]}" />
    <text x="42" y="343" text-anchor="middle" class="mono bar" fill="{t["pill_text_on_blue"]}" font-weight="700">NORMAL</text>

    <rect x="80" y="329" width="52" height="20" rx="4" fill="{t["surface_alt"]}" />
    <text x="106" y="343" text-anchor="middle" class="mono bar" fill="{t["green_hi"]}">main</text>
    <text x="144" y="343" class="mono bar" fill="{t["fg"]}">rakesh.go</text>

    <text id="statusline-meta" x="784" y="343" text-anchor="end" class="mono bar" fill="{t["muted"]}">latest: {html.escape(latest_repo)}  │  go  │  10:2</text>
  </g>

  <!-- Crisp outer border -->
  <rect x="0.5" y="0.5" width="799" height="355" rx="12" fill="none" stroke="{t["border"]}" stroke-width="1" />
</svg>
'''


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


def build_repo_card(buf_num: int, name: str, kind: str, line1: str, line2: str, stack: str, lang_color: str, t: dict) -> str:
    # 395x114 cards: 2 cards + gap = ~800px (flush with 800px workspace on desktop, full width on mobile!)
    return f'''<svg width="395" height="114" viewBox="0 0 395 114" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(name)}: {html.escape(line1)} {html.escape(line2)}">
  <defs>
    <clipPath id="c-clip">
      <rect x="0.5" y="0.5" width="394" height="113" rx="10" />
    </clipPath>
  </defs>
  <g clip-path="url(#c-clip)">
    <rect x="0" y="0" width="395" height="114" fill="{t["bg"]}" />
    <rect x="0" y="0" width="395" height="29" fill="{t["surface"]}" />
    <line x1="0" y1="29.5" x2="395" y2="29.5" stroke="{t["divider"]}" stroke-width="1" />
    <text x="14" y="19" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t["muted"]}">[{buf_num}]</text>
    <text x="41" y="19" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{t["fg"]}">{html.escape(name)}</text>
    <text x="381" y="19" text-anchor="end" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{lang_color}">{html.escape(kind)}</text>

    <text x="16" y="51" font-family="{SANS}" font-size="12.5" fill="{t["fg_soft"]}">{html.escape(line1)}</text>
    <text x="16" y="70" font-family="{SANS}" font-size="12.5" fill="{t["muted"]}">{html.escape(line2)}</text>

    <circle cx="20" cy="95" r="3.8" fill="{lang_color}" />
    <text x="30" y="99" font-family="{MONO}" font-size="11.2" fill="{t["muted"]}">{html.escape(stack)}</text>
    <text x="381" y="99" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="700" fill="{t["muted"]}">↗</text>
  </g>
  <rect x="0.5" y="0.5" width="394" height="113" rx="10" fill="none" stroke="{t["border"]}" stroke-width="1" />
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
        ws = build_workspace(mode, t)
        ET.fromstring(ws)
        (ASSETS / f"workspace-{mode}.svg").write_text(ws, encoding="utf-8")

        for slug, key, label, w in pills:
            svg = build_pill(key, label, w, t)
            ET.fromstring(svg)
            (ASSETS / f"pill-{slug}-{mode}.svg").write_text(svg, encoding="utf-8")

        cards = [
            (
                "clipforge", 1, "clipforge", "CLI · STUDIO",
                "Single-binary video CLI for trimming, merging,",
                "compression presets, 2-pass GIFs, audio & studio.",
                "Go · FFmpeg · SQLite · Docker",
                t["teal"],
            ),
            (
                "dotfiles", 2, "dotfiles", "LINUX ENV",
                "Distro-independent Neovim 0.12+, tmux, Zsh,",
                "Zellij & clangd workstation via GNU Stow.",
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
                "Modular TypeScript car-racing quiz app paired",
                "with Chart.js reporting & CSV export.",
                "TypeScript · Vite · Chart.js",
                t["amber"],
            ),
        ]

        for slug, num, name, kind, l1, l2, stack, color in cards:
            svg = build_repo_card(num, name, kind, l1, l2, stack, color, t)
            ET.fromstring(svg)
            (ASSETS / f"card-{slug}-{mode}.svg").write_text(svg, encoding="utf-8")

    print("Generated unified 800px workspace, pills, and flush 395px repo cards!")


if __name__ == "__main__":
    main()
