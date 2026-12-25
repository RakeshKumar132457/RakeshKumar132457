"""Style 5: Zen Sumi-e / Washi Stationery — Serene Japanese minimalism, Enso ink circle & vermilion hanko seal."""

from common import MONO, SANS, SERIF, PROJECTS, STACK_4COL, StyleSpec, esc

SPEC = StyleSpec(
    id="zen-ink",
    num=5,
    name="Zen Sumi-e / Washi Minimal",
    tagline="Hand-crafted Enso ink ring, misty mountain silhouettes, vermilion hanko monogram seal & serif calm",
    description="Stands out from loud developer profiles through pure quiet confidence. Warm washi paper in light mode, deep sumi ink in dark mode, animated Enso brush arc, drifting mist contour lines, red RK hanko seal, and double-hairline stationery cards.",
    vibe_tags=["Wabi-Sabi Calm", "Sumi-e Ink Art", "Hanko Seal", "Serif Stationery"],
    swatch=["#faf6ee", "#c0392b", "#3d6e4c"],
    hero_width=800,
    link_height=36,
    card_width=394,
    has_stack=True,
    stack_width=800,
)

THEMES = {
    "dark": {
        "bg": "#0e1114",
        "surface": "#14191e",
        "border": "#2a323b",
        "hair": "#1f262e",
        "fg": "#efeae0",
        "fg_soft": "#cbc4b5",
        "muted": "#928c80",
        "seal": "#c4382c",
        "seal_txt": "#ef6b5e",
        "seal_ink": "#fdf8f0",
        "sage": "#82ad8a",
        "gold": "#d6aa55",
        "mist1": "#1b232b",
        "mist2": "#151c23",
        "enso": "#e6dfd1",
    },
    "light": {
        "bg": "#faf6ee",
        "surface": "#f3ede0",
        "border": "#d6cbb8",
        "hair": "#e5dccb",
        "fg": "#1e1c18",
        "fg_soft": "#3a362e",
        "muted": "#5c564a",
        "seal": "#b52d22",
        "seal_txt": "#b52d22",
        "seal_ink": "#faf6ee",
        "sage": "#2f5e3e",
        "gold": "#7a5410",
        "mist1": "#e7dfd0",
        "mist2": "#efe8da",
        "enso": "#2b2822",
    },
}


def build_hero(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 342
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rakesh Kumar — Zen Sumi-e Washi Profile">
  <style>
    .mono  {{ font-family: {MONO}; }}
    .sans  {{ font-family: {SANS}; }}
    .serif {{ font-family: {SERIF}; }}
    @keyframes ensoBreathe {{
      0%, 100% {{ opacity: 0.88; transform: rotate(0deg); }}
      50%      {{ opacity: 0.62; transform: rotate(4deg); }}
    }}
    @keyframes mistDrift {{
      0%, 100% {{ transform: translateX(0px); }}
      50%      {{ transform: translateX(-10px); }}
    }}
    @keyframes moonGlow {{
      0%, 100% {{ opacity: 0.92; }}
      50%      {{ opacity: 0.68; }}
    }}
    .enso {{ transform-origin: 0px 0px; animation: ensoBreathe 9s ease-in-out infinite; }}
    .mist {{ animation: mistDrift 12s ease-in-out infinite; }}
    .moon {{ animation: moonGlow 7s ease-in-out infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .enso, .mist, .moon {{ animation: none !important; }}
    }}
  </style>

  <defs>
    <clipPath id="zn-clip"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" /></clipPath>
    <linearGradient id="zn-mtn" x1="0" y1="180" x2="0" y2="{h}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t["mist1"]}" stop-opacity="0.95" />
      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0.2" />
    </linearGradient>
    <radialGradient id="zn-sun" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t["seal"]}" stop-opacity="0.24" />
      <stop offset="70%" stop-color="{t["gold"]}" stop-opacity="0.06" />
      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" />
    </radialGradient>
  </defs>

  <g clip-path="url(#zn-clip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["bg"]}" />

    <!-- Soft ambient mist hills along lower right -->
    <g class="mist">
      <path d="M 380 342 Q 485 230 595 268 T 820 226 L 820 342 Z" fill="{t["mist2"]}" opacity="0.85" />
      <path d="M 445 342 Q 555 252 662 288 T 825 258 L 825 342 Z" fill="url(#zn-mtn)" />
    </g>

    <!-- Inner double-hairline stationery frame -->
    <rect x="12" y="12" width="{w - 24}" height="{h - 24}" rx="4" fill="none" stroke="{t["border"]}" stroke-width="1" />
    <rect x="16" y="16" width="{w - 32}" height="{h - 32}" rx="2" fill="none" stroke="{t["hair"]}" stroke-width="0.9" />

    <!-- Right-side Enso Zen Brush Circle + Moon/Sun disc (mathematically centered at 634, 162) -->
    <circle cx="634" cy="162" r="96" fill="url(#zn-sun)" class="moon" />
    <g transform="translate(634, 162)">
      <g class="enso">
        <!-- Layered sumi-e brushstroke arcs on exact concentric radii around (0, 0) -->
        <path d="M 24.1 -74.2 A 78 78 0 1 1 -48.0 -61.5" fill="none" stroke="{t["enso"]}" stroke-width="11" stroke-linecap="round" opacity="0.86" />
        <path d="M 32.9 -67.4 A 75 75 0 1 1 -37.5 -65.0" fill="none" stroke="{t["enso"]}" stroke-width="4" stroke-linecap="round" opacity="0.38" />
        <path d="M 21.8 -75.9 A 79 79 0 0 1 76.7 -19.1" fill="none" stroke="{t["enso"]}" stroke-width="6.5" stroke-linecap="round" opacity="0.56" />
      </g>
    </g>
    <!-- Small delicate inner moon & craft glyph -->
    <circle cx="634" cy="162" r="22" fill="{t["seal"]}" opacity="0.16" />
    <circle cx="634" cy="162" r="6" fill="{t["seal"]}" opacity="0.85" />
    <text x="634" y="276" text-anchor="middle" class="mono" font-size="9.8" fill="{t["muted"]}" letter-spacing="2.2">CRAFT · CLARITY · SPEED</text>

    <!-- Left quiet editorial stationery composition -->
    <text x="42" y="56" class="mono" font-size="10" fill="{t["muted"]}" letter-spacing="2.2">SYSTEMS &amp; FULL-STACK · @RAKESHKUMAR132457</text>

    <!-- Traditional Vermilion Hanko Seal Stamp placed cleanly to the left of the name (never collides across fonts!) -->
    <rect x="42" y="76" width="38" height="38" rx="5" fill="{t["seal"]}" />
    <rect x="45.5" y="79.5" width="31" height="31" rx="3" fill="none" stroke="{t["seal_ink"]}" stroke-width="1" opacity="0.7" />
    <text x="61" y="100.5" text-anchor="middle" class="serif" font-size="16" font-weight="700" fill="{t["seal_ink"]}" letter-spacing="0.8">RK</text>

    <text x="94" y="108" class="serif" font-size="38" font-weight="700" fill="{t["fg"]}" letter-spacing="0.3">Rakesh Kumar</text>

    <!-- Delicate gold accent divider -->
    <line x1="42" y1="132" x2="112" y2="132" stroke="{t["gold"]}" stroke-width="2" />
    <line x1="120" y1="132" x2="462" y2="132" stroke="{t["hair"]}" stroke-width="1" />

    <text x="42" y="164" class="serif" font-size="16" fill="{t["sage"]}" font-style="italic">Quiet code. Fast local tools. Systems built to last.</text>

    <text x="42" y="198" class="sans" font-size="13" fill="{t["fg_soft"]}">Full-Stack &amp; Backend Systems Engineer building clean APIs,</text>
    <text x="42" y="218" class="sans" font-size="13" fill="{t["muted"]}">resilient pipelines &amp; single-binary CLI tools in Go and TypeScript.</text>

    <!-- Calm bottom craft signature -->
    <line x1="42" y1="252" x2="462" y2="252" stroke="{t["hair"]}" stroke-width="1" />
    <text x="42" y="276" class="mono" font-size="10.6" fill="{t["fg_soft"]}">WORKSTATION</text>
    <text x="148" y="276" class="mono" font-size="10.6" fill="{t["muted"]}">Linux · Neovim 0.12 · tmux · Zsh · GNU Stow</text>
    <text x="42" y="298" class="mono" font-size="10.6" fill="{t["fg_soft"]}">CURRENTLY</text>
    <text x="148" y="298" class="mono" font-size="10.6" fill="{t["seal_txt"]}">clipforge — Go + FFmpeg + SQLite video CLI</text>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" fill="none" stroke="{t["border"]}" stroke-width="1" />
</svg>
'''


def build_link(mode: str, key: str) -> str:
    t = THEMES[mode]
    cfg = {
        "resume": ("Resume", True, 122),
        "linkedin": ("LinkedIn", False, 128),
        "email": ("Email", False, 106),
    }
    label, primary, w = cfg[key]
    h = 36
    dot = (
        f'<circle cx="17" cy="18" r="4" fill="{t["seal"]}" />'
        if primary
        else f'<circle cx="17" cy="18" r="3.5" fill="none" stroke="{t["sage"]}" stroke-width="1.4" />'
    )
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(label)}">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="5" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />
  <rect x="3.5" y="3.5" width="{w - 7}" height="{h - 7}" rx="3" fill="none" stroke="{t["hair"]}" stroke-width="0.8" />
  {dot}
  <text x="30" y="22.5" font-family="{SERIF}" font-size="13.5" font-weight="700" fill="{t["fg"]}">{label}</text>
  <text x="{w - 13}" y="22" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t["muted"]}">↗</text>
</svg>
'''


def _seal_numeral(idx: int, ink: str) -> str:
    """Vector calligraphic kanji numerals (1-4) so every OS renders identically with zero CJK font fallback risk."""
    if idx == 0:
        return f'<path d="M 21 28 Q 28 26.8 35 28" stroke="{ink}" stroke-width="2.2" stroke-linecap="round" fill="none" />'
    if idx == 1:
        return (
            f'<path d="M 22.5 24.5 Q 28 23.8 33.5 24.5 M 20.5 31.8 Q 28 30.8 35.5 31.8" '
            f'stroke="{ink}" stroke-width="2" stroke-linecap="round" fill="none" />'
        )
    if idx == 2:
        return (
            f'<path d="M 22 22.5 Q 28 22 34 22.5 M 23.2 28 Q 28 27.6 32.8 28 M 20.5 33.5 Q 28 32.7 35.5 33.5" '
            f'stroke="{ink}" stroke-width="1.8" stroke-linecap="round" fill="none" />'
        )
    return (
        f'<path d="M 21 22.5 L 35 22.5 L 34 33.5 L 22 33.5 Z M 26 22.5 Q 25.8 28 23.5 30.5 M 30 22.5 L 30 28.5 Q 30 30 32.5 30" '
        f'stroke="{ink}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" fill="none" />'
    )


def build_card(mode: str, idx: int) -> str:
    t = THEMES[mode]
    p = PROJECTS[idx]
    seal_ink = t["seal_ink"] if idx == 0 else t["gold"]
    w, h = 394, 138
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(p["name"])}: {esc(p["line1"])} {esc(p["line2"])}">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1" />
  <rect x="5" y="5" width="{w - 10}" height="{h - 10}" rx="3.5" fill="none" stroke="{t["hair"]}" stroke-width="0.9" />

  <!-- Small carved seal box with vector kanji numeral -->
  <rect x="16" y="16" width="24" height="24" rx="3" fill="{t["seal"] if idx == 0 else t["surface"]}" stroke="{t["seal"] if idx == 0 else t["border"]}" stroke-width="1" />
  {_seal_numeral(idx, seal_ink)}

  <text x="50" y="33" font-family="{SERIF}" font-size="16.5" font-weight="700" fill="{t["fg"]}">{esc(p["name"])}</text>
  <text x="{w - 18}" y="31" text-anchor="end" font-family="{MONO}" font-size="9.5" fill="{t["sage"]}" letter-spacing="1">{esc(p["short_tag"])}</text>

  <line x1="16" y1="49" x2="{w - 16}" y2="49" stroke="{t["hair"]}" stroke-width="1" />

  <text x="16" y="71" font-family="{SANS}" font-size="12.4" fill="{t["fg_soft"]}">{esc(p["line1"])}</text>
  <text x="16" y="90" font-family="{SANS}" font-size="12.4" fill="{t["muted"]}">{esc(p["line2"])}</text>

  <line x1="16" y1="106" x2="{w - 16}" y2="106" stroke="{t["hair"]}" stroke-width="0.9" />
  <text x="16" y="123" font-family="{MONO}" font-size="10.4" fill="{t["muted"]}">{esc(p["stack"])}</text>
  <text x="{w - 18}" y="123" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t["seal_txt"]}">↗</text>
</svg>
'''


def build_stack(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 126
    col_w = 190
    cols = []
    for i, g in enumerate(STACK_4COL):
        x0 = 24 + i * col_w
        if i > 0:
            cols.append(f'<line x1="{x0 - 12}" y1="36" x2="{x0 - 12}" y2="{h - 14}" stroke="{t["hair"]}" stroke-width="1" />')
        cols.append(f'<text x="{x0}" y="53" font-family="{SERIF}" font-size="12.5" font-weight="700" fill="{t["fg"]}">{esc(g["title"])}</text>')
        for j, line in enumerate(g["lines"]):
            cols.append(f'<text x="{x0}" y="{73 + j * 17}" font-family="{SANS}" font-size="11.3" fill="{t["muted"]}">{esc(line)}</text>')

    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Zen Craftsman Technical Palette">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />
  <rect x="5" y="5" width="{w - 10}" height="{h - 10}" rx="3.5" fill="none" stroke="{t["hair"]}" stroke-width="0.9" />
  <text x="24" y="25" font-family="{MONO}" font-size="9.8" fill="{t["gold"]}" letter-spacing="1.6">CRAFTSMAN&apos;S PALETTE · FULL STACK</text>
  <text x="{w - 24}" y="25" text-anchor="end" font-family="{MONO}" font-size="9.8" fill="{t["muted"]}">LINUX · NEOVIM · TMUX · ZSH</text>
  <line x1="24" y1="34" x2="{w - 24}" y2="34" stroke="{t["hair"]}" stroke-width="1" />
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
