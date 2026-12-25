"""Style 8: Neovim / tmux Split (Refined Baseline) — Authentic 3-pane Neovim 0.12 + live clipforge zsh pane."""

from common import MONO, SANS, PROJECTS, STACK_4COL, StyleSpec, esc

SPEC = StyleSpec(
    id="neovim-pro",
    num=8,
    name="Neovim / tmux Split (Refined Baseline)",
    tagline="Your refined 3-pane Neovim 0.12 + :checkhealth + live clipforge zsh pane for direct comparison",
    description="The sharpest refined version of your original Neovim + tmux workspace — kept right here so you can compare it apples-to-apples against the 7 brand-new visual directions, now paired with a full :Telescope stack bar.",
    vibe_tags=["Neovim 0.12", "tmux 3-Pane", "Live clipforge Bar", "Baseline Reference"],
    swatch=["#0d1117", "#58a6ff", "#3fb950"],
    hero_width=800,
    link_height=34,
    card_width=394,
    has_stack=True,
    stack_width=800,
)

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
        "dim": "#768390",
        "blue": "#58a6ff",
        "blue_soft": "#79c0ff",
        "cyan": "#39c5cf",
        "str": "#a5d6ff",
        "kw": "#ff7b72",
        "ty": "#ffa657",
        "green": "#3fb950",
        "green_hi": "#7ee787",
        "purple": "#a371f7",
        "amber": "#d29922",
        "pill_text_on_blue": "#0d1117",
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
        "dim": "#59636e",
        "blue": "#0969da",
        "blue_soft": "#0550ae",
        "cyan": "#0e7490",
        "str": "#0a3069",
        "kw": "#cf222e",
        "ty": "#953800",
        "green": "#1a7f37",
        "green_hi": "#116329",
        "purple": "#6f42c1",
        "amber": "#8a5700",
        "pill_text_on_blue": "#ffffff",
    },
}


def build_hero(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 356
    bar_y = h - 34
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rakesh Kumar — Neovim 0.12 and tmux workspace">
  <style>
    .mono {{ font-family: {MONO}; }}
    .code {{ font-size: 13px; }}
    .ln   {{ font-size: 12px; fill: {t["dim"]}; }}
    .ln-a {{ font-size: 12px; fill: {t["fg"]}; font-weight: 700; }}
    .bar  {{ font-size: 11.4px; }}
    .chk  {{ font-size: 11.2px; }}
    .kw   {{ fill: {t["kw"]}; }}
    .ty   {{ fill: {t["ty"]}; }}
    .id   {{ fill: {t["fg"]}; }}
    .fld  {{ fill: {t["blue_soft"]}; }}
    .str  {{ fill: {t["str"]}; }}
    .cmt  {{ fill: {t["muted"]}; font-style: italic; }}
    .punc {{ fill: {t["muted"]}; }}
    .hl   {{ fill: {t["green_hi"]}; }}

    @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    @keyframes fillbar {{
      0%   {{ transform: scaleX(0.08); }}
      65%  {{ transform: scaleX(1); }}
      100% {{ transform: scaleX(1); }}
    }}
    .cursor   {{ animation: blink 1.05s step-end infinite; }}
    .live-dot {{ animation: pulse 2.6s ease-in-out infinite; }}
    .prog     {{ transform-origin: 470px 276px; animation: fillbar 4.2s ease-out infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .cursor, .live-dot, .prog {{ animation: none !important; transform: none !important; }}
    }}
  </style>

  <defs>
    <clipPath id="nv-clip"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" /></clipPath>
    <linearGradient id="nv-accent" x1="0" y1="0" x2="{w}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t["blue"]}" />
      <stop offset="50%" stop-color="{t["purple"]}" />
      <stop offset="100%" stop-color="{t["green"]}" />
    </linearGradient>
  </defs>

  <g clip-path="url(#nv-clip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["bg"]}" />
    <rect x="0" y="0" width="{w}" height="2" fill="url(#nv-accent)" opacity="0.9" />

    <!-- Top tmux bar -->
    <rect x="0" y="2" width="{w}" height="32" fill="{t["surface"]}" />
    <line x1="0" y1="34.5" x2="{w}" y2="34.5" stroke="{t["divider"]}" stroke-width="1" />

    <rect x="12" y="7" width="114" height="22" rx="5" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1" />
    <text x="22" y="22" class="mono bar"><tspan fill="{t["blue"]}" font-weight="700">0:</tspan><tspan fill="{t["fg"]}" font-weight="700">rakesh.go*</tspan></text>
    <text x="140" y="22" class="mono bar" fill="{t["muted"]}">1:clipforge</text>
    <text x="234" y="22" class="mono bar" fill="{t["muted"]}">2:zsh</text>

    <circle cx="{w - 152}" cy="18" r="3.5" fill="{t["green"]}" class="live-dot" />
    <text x="{w - 16}" y="22" text-anchor="end" class="mono bar" fill="{t["muted"]}">nvim 0.12 · linux</text>

    <!-- Left pane: rakesh.go -->
    <rect x="0" y="255" width="454" height="23" fill="{t["surface"]}" opacity="0.85" />
    <rect x="13" y="140" width="2.5" height="112" rx="1.25" fill="{t["green"]}" opacity="0.85" />
    <line x1="50.5" y1="35" x2="50.5" y2="{bar_y}" stroke="{t["divider"]}" stroke-width="1" />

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

    <text x="64" y="63" class="mono code"><tspan class="kw">package</tspan><tspan class="id"> rakesh</tspan></text>
    <text x="64" y="86" class="mono code cmt">// Rakesh Kumar · @RakeshKumar132457</text>
    <text x="64" y="109" class="mono code cmt">// Full-Stack &amp; Backend Systems Engineer</text>
    <text x="64" y="132" class="mono code"><tspan class="kw">var</tspan><tspan class="id"> Me </tspan><tspan class="punc">=</tspan><tspan class="ty"> Engineer</tspan><tspan class="punc">{{</tspan></text>

    <text x="86"  y="155" class="mono code fld">Focus:</text>
    <text x="172" y="155" class="mono code"><tspan class="hl">"APIs · Queues · CLI Tools"</tspan><tspan class="punc">,</tspan></text>

    <text x="86"  y="178" class="mono code fld">Craft:</text>
    <text x="172" y="178" class="mono code"><tspan class="str">"Fast local tools, clean code"</tspan><tspan class="punc">,</tspan></text>

    <text x="86"  y="201" class="mono code fld">Shipping:</text>
    <text x="172" y="201" class="mono code"><tspan class="str">"clipforge (Go + FFmpeg)"</tspan><tspan class="punc">,</tspan></text>

    <text x="86"  y="224" class="mono code fld">Editor:</text>
    <text x="172" y="224" class="mono code"><tspan class="str">"Neovim 0.12 · tmux · zsh"</tspan><tspan class="punc">,</tspan></text>

    <text x="86"  y="247" class="mono code fld">Setup:</text>
    <text x="172" y="247" class="mono code"><tspan class="str">"GNU Stow · Linux setup"</tspan><tspan class="punc">,</tspan></text>

    <text x="64" y="270" class="mono code punc">}}</text>
    <rect x="75" y="257" width="8" height="15" rx="1" fill="{t["blue"]}" class="cursor" />

    <!-- Right pane dividers -->
    <line x1="454.5" y1="35" x2="454.5" y2="{bar_y}" stroke="{t["divider"]}" stroke-width="1" />
    <line x1="455" y1="214.5" x2="{w}" y2="214.5" stroke="{t["divider"]}" stroke-width="1" />

    <!-- Top-right: :checkhealth -->
    <rect x="455" y="35" width="345" height="27" fill="{t["surface"]}" opacity="0.55" />
    <line x1="455" y1="62.5" x2="{w}" y2="62.5" stroke="{t["divider"]}" stroke-width="1" />
    <text x="470" y="52.5" class="mono bar" fill="{t["fg"]}" font-weight="700">:checkhealth</text>
    <text x="784" y="52.5" text-anchor="end" class="mono bar" fill="{t["green_hi"]}" font-weight="700">OK</text>

    <text x="470" y="88"  class="mono chk" fill="{t["green_hi"]}" font-weight="700">✓</text>
    <text x="485" y="88"  class="mono chk" fill="{t["blue_soft"]}" font-weight="700">lang</text>
    <text x="530" y="88"  class="mono chk" fill="{t["fg_soft"]}">Go · TS · JS · C · Rust · SQL</text>

    <text x="470" y="114" class="mono chk" fill="{t["green_hi"]}" font-weight="700">✓</text>
    <text x="485" y="114" class="mono chk" fill="{t["blue_soft"]}" font-weight="700">api</text>
    <text x="530" y="114" class="mono chk" fill="{t["fg_soft"]}">Node · NestJS · Express · GQL</text>

    <text x="470" y="140" class="mono chk" fill="{t["green_hi"]}" font-weight="700">✓</text>
    <text x="485" y="140" class="mono chk" fill="{t["blue_soft"]}" font-weight="700">web</text>
    <text x="530" y="140" class="mono chk" fill="{t["fg_soft"]}">React · Next · Angular · Vite</text>

    <text x="470" y="166" class="mono chk" fill="{t["green_hi"]}" font-weight="700">✓</text>
    <text x="485" y="166" class="mono chk" fill="{t["blue_soft"]}" font-weight="700">data</text>
    <text x="530" y="166" class="mono chk" fill="{t["fg_soft"]}">PG · MySQL · Mongo · Redis</text>

    <text x="470" y="192" class="mono chk" fill="{t["green_hi"]}" font-weight="700">✓</text>
    <text x="485" y="192" class="mono chk" fill="{t["blue_soft"]}" font-weight="700">ops</text>
    <text x="530" y="192" class="mono chk" fill="{t["fg_soft"]}">Docker · GCP · AWS · Linux</text>

    <!-- Bottom-right: zsh pane running clipforge -->
    <text x="470" y="236" class="mono bar" fill="{t["muted"]}" font-weight="700">zsh</text>
    <text x="784" y="236" text-anchor="end" class="mono bar" fill="{t["muted"]}">~/code/go/clipforge</text>

    <text x="470" y="261" class="mono chk"><tspan fill="{t["green_hi"]}" font-weight="700">❯ </tspan><tspan fill="{t["fg"]}">clipforge compress </tspan><tspan fill="{t["blue_soft"]}">--preset discord</tspan></text>
    <rect x="470" y="273" width="260" height="6" rx="3" fill="{t["surface_alt"]}" />
    <rect x="470" y="273" width="260" height="6" rx="3" fill="{t["green"]}" class="prog" />
    <text x="784" y="279" text-anchor="end" class="mono" font-size="10.5" fill="{t["green_hi"]}" font-weight="700">done</text>
    <text x="470" y="302" class="mono" font-size="10.8" fill="{t["muted"]}">demo.mp4 · 42.6 MiB → 6.8 MiB</text>

    <!-- Bottom Lualine statusbar -->
    <rect x="0" y="{bar_y}" width="{w}" height="34" fill="{t["surface"]}" />
    <line x1="0" y1="{bar_y + 0.5}" x2="{w}" y2="{bar_y + 0.5}" stroke="{t["divider"]}" stroke-width="1" />

    <rect x="12" y="{bar_y + 7}" width="60" height="20" rx="4" fill="{t["blue"]}" />
    <text x="42" y="{bar_y + 21}" text-anchor="middle" class="mono bar" fill="{t["pill_text_on_blue"]}" font-weight="700">NORMAL</text>

    <rect x="80" y="{bar_y + 7}" width="52" height="20" rx="4" fill="{t["surface_alt"]}" />
    <text x="106" y="{bar_y + 21}" text-anchor="middle" class="mono bar" fill="{t["green_hi"]}">main</text>
    <text x="144" y="{bar_y + 21}" class="mono bar" fill="{t["fg"]}">rakesh.go</text>

    <text x="{w - 16}" y="{bar_y + 21}" text-anchor="end" class="mono bar" fill="{t["muted"]}">latest: clipforge │ go │ 10:2</text>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="none" stroke="{t["border"]}" stroke-width="1" />
</svg>
'''


def build_link(mode: str, key: str) -> str:
    t = THEMES[mode]
    meta = {
        "resume": ("r", "Resume", t["blue_soft"], 100),
        "linkedin": ("l", "LinkedIn", t["green_hi"], 114),
        "email": ("m", "Email", t["purple"], 94),
    }
    kcap, label, accent, w = meta[key]
    h = 34
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(label)}">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="7" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />
  <rect x="6" y="7" width="20" height="20" rx="4" fill="{t["surface_alt"]}" stroke="{t["border"]}" stroke-width="0.8" />
  <text x="16" y="20.5" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{accent}">{kcap}</text>
  <text x="34" y="21" font-family="{MONO}" font-size="12" font-weight="700" fill="{t["fg"]}">{label}</text>
</svg>
'''


def build_card(mode: str, idx: int) -> str:
    t = THEMES[mode]
    p = PROJECTS[idx]
    accents = [t["cyan"], t["purple"], t["blue"], t["amber"]]
    accent = accents[idx]
    w, h = 394, 122
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(p["name"])}: {esc(p["line1"])} {esc(p["line2"])}">
  <defs>
    <clipPath id="nvc-{idx}"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" /></clipPath>
  </defs>
  <g clip-path="url(#nvc-{idx})">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["bg"]}" />
    <rect x="0" y="0" width="{w}" height="30" fill="{t["surface"]}" />
    <line x1="0" y1="30.5" x2="{w}" y2="30.5" stroke="{t["divider"]}" stroke-width="1" />
    <text x="14" y="19.5" font-family="{MONO}" font-size="11" font-weight="700" fill="{t["muted"]}">[{idx + 1}]</text>
    <text x="42" y="19.5" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{t["fg"]}">{esc(p["name"])}</text>
    <text x="{w - 14}" y="19.5" text-anchor="end" font-family="{MONO}" font-size="10.2" font-weight="700" fill="{accent}">{esc(p["tag"])}</text>

    <text x="16" y="54" font-family="{SANS}" font-size="12.4" fill="{t["fg_soft"]}">{esc(p["line1"])}</text>
    <text x="16" y="73" font-family="{SANS}" font-size="12.4" fill="{t["muted"]}">{esc(p["line2"])}</text>

    <circle cx="20" cy="101" r="3.6" fill="{accent}" />
    <text x="31" y="105" font-family="{MONO}" font-size="11" fill="{t["muted"]}">{esc(p["stack"])}</text>
    <text x="{w - 14}" y="105" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="700" fill="{t["muted"]}">↗</text>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{t["border"]}" stroke-width="1" />
</svg>
'''


def build_stack(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 122
    col_w = 192
    accents = [t["blue_soft"], t["green_hi"], t["purple"], t["amber"]]
    cols = []
    for i, g in enumerate(STACK_4COL):
        x0 = 18 + i * col_w
        if i > 0:
            cols.append(f'<line x1="{x0 - 10}" y1="34" x2="{x0 - 10}" y2="{h - 12}" stroke="{t["divider"]}" stroke-width="1" />')
        cols.append(f'<text x="{x0}" y="52" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{accents[i]}">{esc(g["title"].lower())}/</text>')
        for j, line in enumerate(g["lines"]):
            cols.append(f'<text x="{x0}" y="{72 + j * 17}" font-family="{SANS}" font-size="11.3" fill="{t["fg_soft"]}">{esc(line)}</text>')

    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Neovim Telescope Full Stack Picker">
  <defs>
    <clipPath id="nv-st"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" /></clipPath>
  </defs>
  <g clip-path="url(#nv-st)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["bg"]}" />
    <rect x="0" y="0" width="{w}" height="29" fill="{t["surface"]}" />
    <line x1="0" y1="29.5" x2="{w}" y2="29.5" stroke="{t["divider"]}" stroke-width="1" />
    <text x="16" y="19" font-family="{MONO}" font-size="11" font-weight="700" fill="{t["blue_soft"]}">:Telescope stack</text>
    <text x="{w - 16}" y="19" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{t["muted"]}">4 groups · all loaded</text>
    {"".join(cols)}
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{t["border"]}" stroke-width="1" />
</svg>
'''


def build_all(mode: str) -> dict[str, str]:
    out = {
        "hero": build_hero(mode),
        "stack": build_stack(mode),
    }
    for k in ("resume", "linkedin", "email"):
        out[f"link-{k}"] = build_link(mode, k)
    for i, p in enumerate(PROJECTS):
        out[f"card-{p['key']}"] = build_card(mode, i)
    return out
