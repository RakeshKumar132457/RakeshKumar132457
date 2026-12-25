"""Style 2: Swiss Editorial Monograph — International Typographic Style, Dieter Rams & Stripe Press energy."""

from common import MONO, SANS, PROJECTS, STACK_4COL, StyleSpec, esc

SPEC = StyleSpec(
    id="swiss",
    num=2,
    name="Swiss Editorial Monograph",
    tagline="Bold asymmetric typography, vermilion red accent, Bauhaus kinetic dial & gallery whitespace",
    description="Zero gimmicks, pure museum-grade International Typographic Style. Oversized stacked name typography, a slow-orbiting Swiss geometric composition, numbered editorial catalog cards, and razor-sharp hierarchy.",
    vibe_tags=["High Design", "Timeless Minimal", "Kinetic Bauhaus", "Editorial Grid"],
    swatch=["#111214", "#e12d1c", "#f7f6f2"],
    hero_width=800,
    link_height=38,
    card_width=394,
    has_stack=True,
    stack_width=800,
)

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "surface": "#12171f",
        "surface2": "#19202b",
        "border": "#2a323e",
        "rule": "#232a35",
        "fg": "#f4f5f7",
        "fg_soft": "#ced5df",
        "muted": "#8792a2",
        "dim": "#4f5866",
        "red": "#ff4f38",
        "ink_on_red": "#0d1117",
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#f7f6f2",
        "surface2": "#edece6",
        "border": "#d6d4cc",
        "rule": "#e3e1da",
        "fg": "#111214",
        "fg_soft": "#2c2f36",
        "muted": "#5d636e",
        "dim": "#9096a0",
        "red": "#c81e1e",
        "ink_on_red": "#ffffff",
    },
}


def build_hero(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 336
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rakesh Kumar — Swiss Editorial Monograph">
  <style>
    .mono {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
    @keyframes orbit {{
      from {{ transform: rotate(0deg); }}
      to   {{ transform: rotate(360deg); }}
    }}
    @keyframes orbitRev {{
      from {{ transform: rotate(360deg); }}
      to   {{ transform: rotate(0deg); }}
    }}
    .dial-cw  {{ transform-origin: 0px 0px; animation: orbit 22s linear infinite; }}
    .dial-ccw {{ transform-origin: 0px 0px; animation: orbitRev 34s linear infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .dial-cw, .dial-ccw {{ animation: none !important; }}
    }}
  </style>

  <defs>
    <clipPath id="sw-clip"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" /></clipPath>
  </defs>

  <g clip-path="url(#sw-clip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["bg"]}" />

    <!-- Signature Swiss top bar: bold vermilion bar on left, hairline across right -->
    <rect x="0" y="0" width="232" height="5" fill="{t["red"]}" />
    <rect x="232" y="0" width="{w - 232}" height="5" fill="{t["fg"]}" opacity="0.16" />

    <!-- Top masthead header row -->
    <text x="32" y="33" class="mono" font-size="10.2" font-weight="700" fill="{t["red"]}" letter-spacing="1.4">MONOGRAPH 01</text>
    <text x="400" y="33" text-anchor="middle" class="mono" font-size="10.2" fill="{t["muted"]}" letter-spacing="1.2">FULL-STACK &amp; BACKEND SYSTEMS</text>
    <text x="{w - 32}" y="33" text-anchor="end" class="mono" font-size="10.2" fill="{t["muted"]}">@RAKESHKUMAR132457</text>
    <line x1="32" y1="47" x2="{w - 32}" y2="47" stroke="{t["border"]}" stroke-width="1" />

    <!-- Left monumental editorial typography -->
    <text x="32" y="114" class="sans" font-size="54" font-weight="800" fill="{t["fg"]}" letter-spacing="-1.5">Rakesh</text>
    <text x="32" y="176" class="sans" font-size="54" font-weight="800" fill="{t["fg"]}" letter-spacing="-1.5">Kumar<tspan fill="{t["red"]}" dx="2">.</tspan></text>

    <!-- Crisp editorial statement -->
    <text x="34" y="218" class="sans" font-size="14" font-weight="600" fill="{t["fg_soft"]}">Designing resilient APIs, distributed pipelines,</text>
    <text x="34" y="239" class="sans" font-size="14" fill="{t["muted"]}">and fast single-binary CLI tools — built cleanly on Linux.</text>

    <!-- Bottom Swiss index footer -->
    <line x1="32" y1="274" x2="484" y2="274" stroke="{t["rule"]}" stroke-width="1" />
    <text x="34" y="298" class="mono" font-size="10.5" font-weight="700" fill="{t["fg"]}">CRAFT</text>
    <text x="86" y="298" class="mono" font-size="10.5" fill="{t["muted"]}">Go · TypeScript · C/C++ · Rust · SQL</text>
    <text x="34" y="316" class="mono" font-size="10.5" font-weight="700" fill="{t["fg"]}">ENV</text>
    <text x="86" y="316" class="mono" font-size="10.5" fill="{t["muted"]}">Neovim 0.12 · tmux · Zsh · GNU Stow</text>

    <!-- Vertical Swiss grid divider -->
    <line x1="510" y1="47" x2="510" y2="{h - 20}" stroke="{t["border"]}" stroke-width="1" />

    <!-- Right side: Bauhaus / Müller-Brockmann Kinetic Poster Geometry -->
    <rect x="526" y="64" width="242" height="200" fill="{t["surface"]}" stroke="{t["rule"]}" stroke-width="1" />

    <!-- Subtle Swiss grid hairlines inside poster box -->
    <line x1="647" y1="64" x2="647" y2="264" stroke="{t["rule"]}" stroke-width="0.9" />
    <line x1="526" y1="164" x2="768" y2="164" stroke="{t["rule"]}" stroke-width="0.9" />

    <!-- Concentric geometric Swiss sculpture -->
    <g transform="translate(647, 164)">
      <circle cx="0" cy="0" r="76" fill="none" stroke="{t["border"]}" stroke-width="1.2" />
      <g class="dial-ccw">
        <circle cx="0" cy="0" r="56" fill="none" stroke="{t["fg"]}" stroke-width="1.6" stroke-dasharray="140 220" />
        <circle cx="0" cy="-56" r="4" fill="{t["fg"]}" />
      </g>
      <circle cx="0" cy="0" r="34" fill="{t["red"]}" />
      <circle cx="0" cy="0" r="14" fill="{t["bg"]}" />
      <g class="dial-cw">
        <line x1="0" y1="0" x2="0" y2="-74" stroke="{t["fg"]}" stroke-width="1.8" />
        <circle cx="0" cy="-74" r="4.5" fill="{t["red"]}" />
        <rect x="-2.5" y="42" width="5" height="5" fill="{t["fg"]}" />
      </g>
    </g>

    <!-- Right caption colophon -->
    <text x="526" y="294" class="mono" font-size="10" font-weight="700" fill="{t["fg"]}" letter-spacing="0.8">FIG. A — PRECISION &amp; CLARITY</text>
    <text x="526" y="314" class="mono" font-size="10" fill="{t["muted"]}">SHIPPING: clipforge (Go + FFmpeg)</text>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" fill="none" stroke="{t["border"]}" stroke-width="1" />
</svg>
'''


def build_link(mode: str, key: str) -> str:
    t = THEMES[mode]
    if key == "resume":
        w, h = 138, 38
        return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Resume">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="4" fill="{t["red"]}" />
  <rect x="12" y="14" width="10" height="10" fill="{t["ink_on_red"]}" />
  <text x="32" y="23.5" font-family="{SANS}" font-size="13" font-weight="700" fill="{t["ink_on_red"]}">Resume</text>
  <text x="{w - 14}" y="23.5" text-anchor="end" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{t["ink_on_red"]}">↗</text>
</svg>
'''
    cfg = {
        "linkedin": ("02", "LinkedIn", 142),
        "email": ("03", "Email", 118),
    }
    num, label, w = cfg[key]
    h = 38
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(label)}">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="4" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />
  <text x="14" y="23" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["red"]}">{num}</text>
  <text x="38" y="23.5" font-family="{SANS}" font-size="13" font-weight="700" fill="{t["fg"]}">{label}</text>
  <text x="{w - 14}" y="23.5" text-anchor="end" font-family="{MONO}" font-size="12" fill="{t["muted"]}">↗</text>
</svg>
'''


def build_card(mode: str, idx: int) -> str:
    t = THEMES[mode]
    p = PROJECTS[idx]
    w, h = 394, 138
    top_bar = t["red"] if idx == 0 else t["fg"]
    num = f"0{idx + 1}"
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(p["name"])}: {esc(p["line1"])} {esc(p["line2"])}">
  <defs>
    <clipPath id="swc-{idx}"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="5" /></clipPath>
  </defs>
  <g clip-path="url(#swc-{idx})">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["bg"]}" />
    <rect x="0" y="0" width="{w}" height="3.5" fill="{top_bar}" />

    <text x="18" y="34" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t["red"] if idx == 0 else t["muted"]}">{num}</text>
    <text x="44" y="35" font-family="{SANS}" font-size="17" font-weight="800" fill="{t["fg"]}" letter-spacing="-0.3">{esc(p["name"])}</text>
    <text x="{w - 18}" y="33" text-anchor="end" font-family="{MONO}" font-size="9.8" font-weight="700" fill="{t["muted"]}" letter-spacing="0.9">{esc(p["short_tag"])}</text>

    <line x1="18" y1="47" x2="{w - 18}" y2="47" stroke="{t["rule"]}" stroke-width="1" />

    <text x="18" y="69" font-family="{SANS}" font-size="12.6" fill="{t["fg_soft"]}">{esc(p["line1"])}</text>
    <text x="18" y="88" font-family="{SANS}" font-size="12.6" fill="{t["muted"]}">{esc(p["line2"])}</text>

    <line x1="18" y1="106" x2="{w - 18}" y2="106" stroke="{t["rule"]}" stroke-width="1" />
    <text x="18" y="124" font-family="{MONO}" font-size="10.8" fill="{t["muted"]}">{esc(p["stack"])}</text>
    <text x="{w - 18}" y="124" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="700" fill="{t["fg"]}">↗</text>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="5" fill="none" stroke="{t["border"]}" stroke-width="1" />
</svg>
'''


def build_stack(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 122
    col_w = 190
    items = []
    for i, g in enumerate(STACK_4COL):
        x0 = 22 + i * col_w
        if i > 0:
            items.append(f'<line x1="{x0 - 12}" y1="34" x2="{x0 - 12}" y2="{h - 14}" stroke="{t["rule"]}" stroke-width="1" />')
        items.append(
            f'<text x="{x0}" y="52">'
            f'<tspan font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["red"]}">{g["roman"]} </tspan>'
            f'<tspan font-family="{SANS}" font-size="11.5" font-weight="800" fill="{t["fg"]}">{esc(g["title"])}</tspan>'
            f"</text>"
        )
        for j, line in enumerate(g["lines"]):
            items.append(f'<text x="{x0}" y="{72 + j * 17}" font-family="{SANS}" font-size="11.5" fill="{t["muted"]}">{esc(line)}</text>')

    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Swiss Editorial Stack Colophon">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="5" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />
  <text x="22" y="23" font-family="{MONO}" font-size="10" font-weight="700" fill="{t["muted"]}" letter-spacing="1.2">COLOPHON — TECHNICAL INDEX</text>
  <text x="{w - 22}" y="23" text-anchor="end" font-family="{MONO}" font-size="10" fill="{t["muted"]}">NEOVIM 0.12 · TMUX · ZSH · LINUX</text>
  <line x1="22" y1="32" x2="{w - 22}" y2="32" stroke="{t["border"]}" stroke-width="1" />
  {"".join(items)}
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
