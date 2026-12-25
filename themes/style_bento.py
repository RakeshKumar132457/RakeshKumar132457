"""Style 4: Bento Aurora Product Showcase — Apple Keynote × Linear × Raycast multi-tile bento grid."""

from common import MONO, SANS, PROJECTS, STACK_4COL, StyleSpec, esc

SPEC = StyleSpec(
    id="bento",
    num=4,
    name="Bento Aurora Showcase",
    tagline="Asymmetric 5-tile Apple/Linear bento grid, luminous aurora mesh glow & orbiting core radar",
    description="Flagship modern product-launch aesthetic. Breaks out of the single-box hero into an asymmetric 5-tile Bento grid with ambient radial aurora lighting, orbiting core language radar, Raycast-style dock links, and squircle icon project tiles.",
    vibe_tags=["Apple / Linear Bento", "Aurora Glow", "Orbiting Radar", "Modern Product"],
    swatch=["#131924", "#818cf8", "#38bdf8"],
    hero_width=800,
    link_height=40,
    card_width=394,
    has_stack=True,
    stack_width=800,
)

THEMES = {
    "dark": {
        "tile": "#131924",
        "tile2": "#192231",
        "border": "#263348",
        "fg": "#f8fafc",
        "fg_soft": "#cbd5e1",
        "muted": "#8c9cb5",
        "indigo": "#818cf8",
        "cyan": "#38bdf8",
        "emerald": "#34d399",
        "amber": "#fbbf24",
        "rose": "#fb7185",
        "chip_bg": "#1b2435",
        "glow_op": "0.24",
        "ink_on_hi": "#0b1120",
    },
    "light": {
        "tile": "#f8fafd",
        "tile2": "#edf2f9",
        "border": "#d6e0ee",
        "fg": "#0f172a",
        "fg_soft": "#283548",
        "muted": "#475569",
        "indigo": "#4338ca",
        "cyan": "#0369a1",
        "emerald": "#046c4e",
        "amber": "#9a4706",
        "rose": "#be123c",
        "chip_bg": "#e8eef7",
        "glow_op": "0.14",
        "ink_on_hi": "#ffffff",
    },
}


def build_hero(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 356
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rakesh Kumar — Bento Aurora Product Showcase">
  <style>
    .mono {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
    @keyframes spinSlow {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes spinRev  {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
    @keyframes breathe  {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.4; }} }}
    .orb1 {{ transform-origin: 0px 0px; animation: spinSlow 18s linear infinite; }}
    .orb2 {{ transform-origin: 0px 0px; animation: spinRev 28s linear infinite; }}
    .dot  {{ animation: breathe 2.6s ease-in-out infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .orb1, .orb2, .dot {{ animation: none !important; }}
    }}
  </style>

  <defs>
    <clipPath id="bt-t1"><rect x="0.5" y="0.5" width="511" height="213" rx="16" /></clipPath>
    <clipPath id="bt-t2"><rect x="524.5" y="0.5" width="275" height="213" rx="16" /></clipPath>
    <radialGradient id="aur-a" cx="85%" cy="15%" r="65%">
      <stop offset="0%" stop-color="{t["indigo"]}" stop-opacity="{t["glow_op"]}" />
      <stop offset="55%" stop-color="{t["cyan"]}" stop-opacity="0.08" />
      <stop offset="100%" stop-color="{t["tile"]}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="aur-b" cx="50%" cy="50%" r="55%">
      <stop offset="0%" stop-color="{t["cyan"]}" stop-opacity="{t["glow_op"]}" />
      <stop offset="100%" stop-color="{t["tile"]}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="bt-stroke" x1="0" y1="0" x2="512" y2="214" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t["indigo"]}" stop-opacity="0.65" />
      <stop offset="50%" stop-color="{t["border"]}" stop-opacity="1" />
      <stop offset="100%" stop-color="{t["cyan"]}" stop-opacity="0.55" />
    </linearGradient>
  </defs>

  <!-- TILE 1: Main Identity Bento Card (0..512, 0..214) -->
  <g clip-path="url(#bt-t1)">
    <rect x="0" y="0" width="512" height="214" fill="{t["tile"]}" />
    <rect x="0" y="0" width="512" height="214" fill="url(#aur-a)" />

    <!-- Status pill -->
    <rect x="26" y="24" width="296" height="26" rx="13" fill="{t["chip_bg"]}" stroke="{t["border"]}" stroke-width="1" />
    <circle cx="40" cy="37" r="4" fill="{t["emerald"]}" class="dot" />
    <text x="52" y="41" class="sans" font-size="11.5" font-weight="600" fill="{t["fg_soft"]}">Full-Stack &amp; Backend Systems Engineer</text>

    <text x="26" y="102" class="sans" font-size="40" font-weight="800" fill="{t["fg"]}" letter-spacing="-1">Rakesh Kumar</text>
    <text x="26" y="133" class="sans" font-size="12.6" fill="{t["fg_soft"]}">Building resilient APIs, event pipelines &amp; single-binary CLI tools.</text>
    <text x="26" y="154" class="sans" font-size="12.4" fill="{t["muted"]}">Clean systems on Linux with Neovim 0.12, tmux &amp; GNU Stow.</text>

    <!-- Bottom clean metadata chips -->
    <rect x="26" y="172" width="160" height="24" rx="7" fill="{t["chip_bg"]}" />
    <text x="38" y="188" class="mono" font-size="10.8" fill="{t["indigo"]}" font-weight="700">@RakeshKumar132457</text>

    <rect x="196" y="172" width="218" height="24" rx="7" fill="{t["chip_bg"]}" />
    <text x="208" y="188" class="mono" font-size="10.8" fill="{t["cyan"]}" font-weight="700">Shipping: clipforge (Go CLI)</text>
  </g>
  <rect x="0.5" y="0.5" width="511" height="213" rx="16" fill="none" stroke="url(#bt-stroke)" stroke-width="1.2" />

  <!-- TILE 2: Orbiting Core Engine Radar (524..800, 0..214) -->
  <g clip-path="url(#bt-t2)">
    <rect x="524" y="0" width="276" height="214" fill="{t["tile"]}" />
    <rect x="524" y="0" width="276" height="214" fill="url(#aur-b)" />
    <text x="544" y="29" class="mono" font-size="10" font-weight="700" fill="{t["muted"]}" letter-spacing="1.1">CORE ENGINE</text>
    <text x="780" y="29" text-anchor="end" class="mono" font-size="10" font-weight="700" fill="{t["cyan"]}">LOCAL FIRST</text>

    <g transform="translate(662, 118)">
      <circle cx="0" cy="0" r="68" fill="none" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="4 4" />
      <circle cx="0" cy="0" r="46" fill="none" stroke="{t["border"]}" stroke-width="1" />
      <!-- Outer slow orbit -->
      <g class="orb2">
        <circle cx="0" cy="-68" r="5" fill="{t["cyan"]}" />
        <circle cx="68" cy="0" r="4.5" fill="{t["emerald"]}" />
        <circle cx="-68" cy="0" r="4.5" fill="{t["amber"]}" />
      </g>
      <!-- Inner orbit -->
      <g class="orb1">
        <circle cx="0" cy="-46" r="4" fill="{t["indigo"]}" />
        <circle cx="0" cy="46" r="3.5" fill="{t["rose"]}" />
      </g>
      <!-- Center badge -->
      <circle cx="0" cy="0" r="24" fill="{t["tile2"]}" stroke="{t["indigo"]}" stroke-width="1.5" />
      <text x="0" y="5" text-anchor="middle" class="mono" font-size="13" font-weight="800" fill="{t["fg"]}">RK</text>
    </g>

    <!-- Corner language micro-labels -->
    <text x="544" y="198" class="mono" font-size="10" font-weight="700" fill="{t["cyan"]}">Go</text>
    <text x="606" y="198" class="mono" font-size="10" font-weight="700" fill="{t["indigo"]}">TS</text>
    <text x="662" y="198" text-anchor="middle" class="mono" font-size="10" font-weight="700" fill="{t["amber"]}">C/C++</text>
    <text x="724" y="198" class="mono" font-size="10" font-weight="700" fill="{t["rose"]}">Rust</text>
    <text x="780" y="198" text-anchor="end" class="mono" font-size="10" font-weight="700" fill="{t["emerald"]}">SQL</text>
  </g>
  <rect x="524.5" y="0.5" width="275" height="213" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1.1" />

  <!-- BOTTOM ROW: 3 Mini Bento Feature Tiles (y=226..356, h=130) -->
  <!-- Tile 3: Backend & APIs -->
  <rect x="0.5" y="226.5" width="257" height="129" rx="16" fill="{t["tile"]}" stroke="{t["border"]}" stroke-width="1.1" />
  <rect x="18" y="244" width="32" height="32" rx="9" fill="{t["chip_bg"]}" stroke="{t["indigo"]}" stroke-width="1.1" />
  <rect x="25" y="252" width="18" height="4" rx="1.5" fill="{t["indigo"]}" />
  <rect x="25" y="259" width="18" height="4" rx="1.5" fill="{t["indigo"]}" opacity="0.7" />
  <rect x="25" y="266" width="12" height="4" rx="1.5" fill="{t["indigo"]}" opacity="0.45" />
  <text x="60" y="265" class="sans" font-size="14" font-weight="700" fill="{t["fg"]}">Backend &amp; APIs</text>
  <text x="18" y="302" class="sans" font-size="12" fill="{t["fg_soft"]}">Go · Node.js · NestJS · Express</text>
  <text x="18" y="322" class="sans" font-size="12" fill="{t["muted"]}">GraphQL · REST · Queues · FFmpeg</text>

  <!-- Tile 4: Modern Web -->
  <rect x="270.5" y="226.5" width="259" height="129" rx="16" fill="{t["tile"]}" stroke="{t["border"]}" stroke-width="1.1" />
  <rect x="288" y="244" width="32" height="32" rx="9" fill="{t["chip_bg"]}" stroke="{t["cyan"]}" stroke-width="1.1" />
  <rect x="295" y="252" width="18" height="16" rx="2.5" fill="none" stroke="{t["cyan"]}" stroke-width="1.5" />
  <line x1="295" y1="257" x2="313" y2="257" stroke="{t["cyan"]}" stroke-width="1.3" />
  <text x="330" y="265" class="sans" font-size="14" font-weight="700" fill="{t["fg"]}">Frontend &amp; Web</text>
  <text x="288" y="302" class="sans" font-size="12" fill="{t["fg_soft"]}">TypeScript · React · Next.js</text>
  <text x="288" y="322" class="sans" font-size="12" fill="{t["muted"]}">Angular · Tailwind CSS · Vite</text>

  <!-- Tile 5: Data & Cloud -->
  <rect x="542.5" y="226.5" width="257" height="129" rx="16" fill="{t["tile"]}" stroke="{t["border"]}" stroke-width="1.1" />
  <rect x="560" y="244" width="32" height="32" rx="9" fill="{t["chip_bg"]}" stroke="{t["emerald"]}" stroke-width="1.1" />
  <polyline points="569,255 574,260 569,265" fill="none" stroke="{t["emerald"]}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" />
  <line x1="577" y1="265" x2="584" y2="265" stroke="{t["emerald"]}" stroke-width="1.7" stroke-linecap="round" />
  <text x="602" y="265" class="sans" font-size="14" font-weight="700" fill="{t["fg"]}">Data &amp; Systems</text>
  <text x="560" y="302" class="sans" font-size="11.5" fill="{t["fg_soft"]}">Postgres · MySQL · Mongo · Redis</text>
  <text x="560" y="322" class="sans" font-size="11.3" fill="{t["muted"]}">SQLite · GCP · AWS · Docker · Linux</text>
</svg>
'''


def build_link(mode: str, key: str) -> str:
    t = THEMES[mode]
    h = 40
    if key == "resume":
        w = 136
        return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Resume">
  <defs>
    <linearGradient id="bt-btn" x1="0" y1="0" x2="{w}" y2="{h}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t["indigo"]}" />
      <stop offset="100%" stop-color="{t["cyan"]}" />
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="20" fill="url(#bt-btn)" />
  <rect x="15" y="12" width="12" height="16" rx="2" fill="none" stroke="{t["ink_on_hi"]}" stroke-width="1.6" />
  <line x1="18" y1="17" x2="24" y2="17" stroke="{t["ink_on_hi"]}" stroke-width="1.4" />
  <line x1="18" y1="21" x2="24" y2="21" stroke="{t["ink_on_hi"]}" stroke-width="1.4" />
  <text x="36" y="24.5" font-family="{SANS}" font-size="13" font-weight="700" fill="{t["ink_on_hi"]}">Resume</text>
  <text x="{w - 16}" y="24.5" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="700" fill="{t["ink_on_hi"]}">↗</text>
</svg>
'''
    if key == "linkedin":
        w = 138
        return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="LinkedIn">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="20" fill="{t["tile"]}" stroke="{t["border"]}" stroke-width="1.1" />
  <rect x="13" y="11" width="18" height="18" rx="5" fill="{t["chip_bg"]}" stroke="{t["cyan"]}" stroke-width="1" />
  <text x="22" y="23.5" text-anchor="middle" font-family="{SANS}" font-size="10.5" font-weight="800" fill="{t["cyan"]}">in</text>
  <text x="40" y="24.5" font-family="{SANS}" font-size="13" font-weight="600" fill="{t["fg"]}">LinkedIn</text>
  <text x="{w - 15}" y="24.5" text-anchor="end" font-family="{MONO}" font-size="12" fill="{t["muted"]}">↗</text>
</svg>
'''
    w = 118
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Email">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="20" fill="{t["tile"]}" stroke="{t["border"]}" stroke-width="1.1" />
  <rect x="13" y="13" width="18" height="14" rx="3" fill="none" stroke="{t["emerald"]}" stroke-width="1.4" />
  <polyline points="14,15 22,21 30,15" fill="none" stroke="{t["emerald"]}" stroke-width="1.4" />
  <text x="40" y="24.5" font-family="{SANS}" font-size="13" font-weight="600" fill="{t["fg"]}">Email</text>
  <text x="{w - 15}" y="24.5" text-anchor="end" font-family="{MONO}" font-size="12" fill="{t["muted"]}">↗</text>
</svg>
'''


def _card_icon(key: str, accent: str) -> str:
    if key == "clipforge":
        return f'<polygon points="29,24 29,36 39,30" fill="{accent}" />'
    if key == "dotfiles":
        return (
            f'<polyline points="26,25 31,30 26,35" fill="none" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" />'
            f'<line x1="33" y1="35" x2="39" y2="35" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" />'
        )
    if key == "goapp":
        return (
            f'<rect x="25" y="23" width="16" height="3.5" rx="1.2" fill="{accent}" />'
            f'<rect x="25" y="28.5" width="16" height="3.5" rx="1.2" fill="{accent}" opacity="0.72" />'
            f'<rect x="25" y="34" width="11" height="3.5" rx="1.2" fill="{accent}" opacity="0.48" />'
        )
    return (
        f'<rect x="25" y="31" width="4" height="7" rx="1" fill="{accent}" opacity="0.55" />'
        f'<rect x="31" y="27" width="4" height="11" rx="1" fill="{accent}" opacity="0.8" />'
        f'<rect x="37" y="23" width="4" height="15" rx="1" fill="{accent}" />'
    )


def build_card(mode: str, idx: int) -> str:
    t = THEMES[mode]
    p = PROJECTS[idx]
    accents = [t["cyan"], t["indigo"], t["emerald"], t["amber"]]
    accent = accents[idx]
    w, h = 394, 142
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(p["name"])}: {esc(p["line1"])} {esc(p["line2"])}">
  <defs>
    <clipPath id="btc-{idx}"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" /></clipPath>
    <radialGradient id="btg-{idx}" cx="92%" cy="8%" r="55%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{t["glow_op"]}" />
      <stop offset="100%" stop-color="{t["tile"]}" stop-opacity="0" />
    </radialGradient>
  </defs>
  <g clip-path="url(#btc-{idx})">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["tile"]}" />
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#btg-{idx})" />

    <!-- Squircle icon badge -->
    <rect x="17" y="14" width="32" height="32" rx="9" fill="{t["chip_bg"]}" stroke="{accent}" stroke-width="1.1" />
    {_card_icon(p["key"], accent)}

    <text x="60" y="31" font-family="{SANS}" font-size="15.5" font-weight="800" fill="{t["fg"]}">{esc(p["name"])}</text>
    <text x="60" y="45" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{accent}">{esc(p["tag"])}</text>
    <text x="{w - 18}" y="32" text-anchor="end" font-family="{MONO}" font-size="13" font-weight="700" fill="{t["muted"]}">↗</text>

    <text x="18" y="74" font-family="{SANS}" font-size="12.4" fill="{t["fg_soft"]}">{esc(p["line1"])}</text>
    <text x="18" y="93" font-family="{SANS}" font-size="12.4" fill="{t["muted"]}">{esc(p["line2"])}</text>

    <rect x="18" y="109" width="248" height="22" rx="11" fill="{t["chip_bg"]}" />
    <circle cx="30" cy="120" r="3" fill="{accent}" />
    <text x="39" y="124" font-family="{MONO}" font-size="10.4" fill="{t["fg_soft"]}">{esc(p["stack"])}</text>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1.1" />
</svg>
'''


def build_stack(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 118
    accents = [t["indigo"], t["cyan"], t["rose"], t["emerald"]]
    col_w = 192
    cols = []
    for i, g in enumerate(STACK_4COL):
        x0 = 20 + i * col_w
        if i > 0:
            cols.append(f'<line x1="{x0 - 10}" y1="20" x2="{x0 - 10}" y2="{h - 18}" stroke="{t["border"]}" stroke-width="1" />')
        cols.append(f'<circle cx="{x0 + 4}" cy="29" r="3.5" fill="{accents[i]}" />')
        cols.append(f'<text x="{x0 + 14}" y="33" font-family="{SANS}" font-size="11.8" font-weight="700" fill="{t["fg"]}">{esc(g["title"])}</text>')
        for j, line in enumerate(g["lines"]):
            cols.append(f'<text x="{x0}" y="{56 + j * 18}" font-family="{SANS}" font-size="11.4" fill="{t["muted"]}">{esc(line)}</text>')

    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Bento Full Technical Stack">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="{t["tile"]}" stroke="{t["border"]}" stroke-width="1.1" />
  {"".join(cols)}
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
