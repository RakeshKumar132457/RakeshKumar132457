"""Style 1: Architectural CAD Blueprint — NASA technical drawing × precision engineering schematic."""

from common import MONO, SANS, PROJECTS, STACK_4COL, StyleSpec, esc

SPEC = StyleSpec(
    id="blueprint",
    num=1,
    name="Architectural CAD Blueprint",
    tagline="Precision drafting sheet, orthogonal signal buses, bespoke vector schematics & CAD title block",
    description="Treats your GitHub profile like a real engineering drawing — fine millimeter drafting grid, registration crosshairs, animated schematic bus traces, mini wireframe diagrams inside each project plate, and a structured Bill of Materials.",
    vibe_tags=["Technical Drawing", "Animated Bus Traces", "CAD Precision", "High Contrast"],
    swatch=["#0b1628", "#38bdf8", "#f59e0b"],
    hero_width=800,
    link_height=36,
    card_width=394,
    has_stack=True,
    stack_width=800,
)

THEMES = {
    "dark": {
        "bg": "#081221",
        "surface": "#0d1b30",
        "surface2": "#12243f",
        "grid_sm": "#11223b",
        "grid_lg": "#193357",
        "border": "#275382",
        "line": "#38bdf8",
        "line_dim": "#1d4e7a",
        "fg": "#eef7ff",
        "fg_soft": "#bdd7f0",
        "muted": "#7ba3c7",
        "amber": "#f59e0b",
        "emerald": "#34d399",
        "violet": "#a78bfa",
        "ink_on_accent": "#07111e",
    },
    "light": {
        "bg": "#f4f8fc",
        "surface": "#eaf2fa",
        "surface2": "#dfeaf6",
        "grid_sm": "#e2ecf6",
        "grid_lg": "#cddff0",
        "border": "#2b6ca3",
        "line": "#0369a1",
        "line_dim": "#7eb3dc",
        "fg": "#0b2239",
        "fg_soft": "#244766",
        "muted": "#426585",
        "amber": "#9a3412",
        "emerald": "#0b5d56",
        "violet": "#6d28d9",
        "ink_on_accent": "#ffffff",
    },
}


def _crosshair(cx: float, cy: float, color: str, r: float = 5) -> str:
    return (
        f'<g stroke="{color}" stroke-width="1" opacity="0.8">'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" />'
        f'<line x1="{cx - r - 3}" y1="{cy}" x2="{cx + r + 3}" y2="{cy}" />'
        f'<line x1="{cx}" y1="{cy - r - 3}" x2="{cx}" y2="{cy + r + 3}" />'
        f"</g>"
    )


def build_hero(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 348
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rakesh Kumar — Architectural CAD Blueprint Systems Profile">
  <style>
    .mono {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
    @keyframes flow {{
      from {{ stroke-dashoffset: 64; }}
      to   {{ stroke-dashoffset: 0; }}
    }}
    @keyframes flowRev {{
      from {{ stroke-dashoffset: 0; }}
      to   {{ stroke-dashoffset: 64; }}
    }}
    @keyframes slowSpin {{
      from {{ transform: rotate(0deg); }}
      to   {{ transform: rotate(360deg); }}
    }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    .bus-a {{ stroke-dasharray: 8 24; animation: flow 2.8s linear infinite; }}
    .bus-b {{ stroke-dasharray: 6 26; animation: flowRev 3.4s linear infinite; }}
    .reticle {{ transform-origin: 0px 0px; animation: slowSpin 26s linear infinite; }}
    .led {{ animation: pulse 2.4s ease-in-out infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .bus-a, .bus-b, .reticle, .led {{ animation: none !important; }}
    }}
  </style>

  <defs>
    <clipPath id="bp-clip"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" /></clipPath>
    <pattern id="bp-grid" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="{t["grid_sm"]}" stroke-width="0.7" />
    </pattern>
    <pattern id="bp-grid-lg" width="100" height="100" patternUnits="userSpaceOnUse">
      <path d="M 100 0 L 0 0 0 100" fill="none" stroke="{t["grid_lg"]}" stroke-width="1" />
    </pattern>
  </defs>

  <g clip-path="url(#bp-clip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["bg"]}" />
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#bp-grid)" />
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#bp-grid-lg)" />

    <!-- Inner technical drafting border -->
    <rect x="11" y="11" width="{w - 22}" height="{h - 22}" rx="4" fill="none" stroke="{t["border"]}" stroke-width="1.2" />
    <rect x="15" y="15" width="{w - 30}" height="{h - 30}" rx="2" fill="none" stroke="{t["line_dim"]}" stroke-width="0.7" opacity="0.65" />

    <!-- Corner registration marks -->
    {_crosshair(25, 25, t["line"], 4)}
    {_crosshair(w - 25, 25, t["line"], 4)}
    {_crosshair(25, h - 25, t["line"], 4)}

    <!-- Top dimension bar -->
    <line x1="42" y1="25" x2="254" y2="25" stroke="{t["line_dim"]}" stroke-width="0.9" />
    <line x1="546" y1="25" x2="{w - 42}" y2="25" stroke="{t["line_dim"]}" stroke-width="0.9" />
    <polygon points="42,25 49,22 49,28" fill="{t["line"]}" />
    <polygon points="{w - 42},25 {w - 49},22 {w - 49},28" fill="{t["line"]}" />
    <text x="400" y="29" text-anchor="middle" class="mono" font-size="10.5" font-weight="700" fill="{t["line"]}" letter-spacing="1.2">SCALE 1:1 · 800.0 mm · DWG RK-01</text>

    <!-- Left main architectural spec elevation -->
    <rect x="30" y="48" width="234" height="22" rx="3" fill="{t["surface2"]}" stroke="{t["line_dim"]}" stroke-width="1" />
    <circle cx="43" cy="59" r="3" fill="{t["amber"]}" />
    <text x="54" y="63" class="mono" font-size="10.2" font-weight="700" fill="{t["line"]}" letter-spacing="0.8">SYSTEMS ARCHITECTURE SPEC</text>

    <text x="30" y="112" class="sans" font-size="37" font-weight="800" fill="{t["fg"]}" letter-spacing="1.2">RAKESH KUMAR</text>
    <text x="30" y="138" class="sans" font-size="14.5" font-weight="600" fill="{t["line"]}">Full-Stack &amp; Backend Systems Engineer</text>

    <line x1="30" y1="154" x2="412" y2="154" stroke="{t["line_dim"]}" stroke-width="1" stroke-dasharray="4 3" />

    <!-- Spec bullet rows -->
    <g>
      <circle cx="36" cy="178" r="3" fill="none" stroke="{t["line"]}" stroke-width="1.3" />
      <text x="48" y="182" class="sans" font-size="12.5" fill="{t["fg_soft"]}">APIs, event pipelines &amp; single-binary CLI tools</text>

      <circle cx="36" cy="204" r="3" fill="none" stroke="{t["amber"]}" stroke-width="1.3" />
      <text x="48" y="208" class="sans" font-size="12.5" fill="{t["fg_soft"]}">Fast local utilities — clean architecture, zero bloat</text>

      <circle cx="36" cy="230" r="3" fill="none" stroke="{t["emerald"]}" stroke-width="1.3" />
      <text x="48" y="234" class="sans" font-size="12.5" fill="{t["fg_soft"]}">Linux workstation · Neovim 0.12 · tmux · GNU Stow</text>
    </g>

    <!-- Bottom-left drafting calibration ruler -->
    <rect x="30" y="262" width="388" height="58" rx="4" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />
    <line x1="30" y1="286" x2="418" y2="286" stroke="{t["line_dim"]}" stroke-width="0.8" />
    <text x="42" y="278" class="mono" font-size="10" font-weight="700" fill="{t["muted"]}">PRIMARY BUILD</text>
    <text x="406" y="278" text-anchor="end" class="mono" font-size="10" font-weight="700" fill="{t["amber"]}">clipforge · Go + FFmpeg + SQLite</text>
    <text x="42" y="307" class="mono" font-size="10.8" fill="{t["fg_soft"]}">CORE:</text>
    <text x="86" y="307" class="mono" font-size="10.8" font-weight="700" fill="{t["line"]}">Go · TypeScript · C/C++ · Rust · SQL · Linux</text>

    <!-- Vertical drafting partition -->
    <line x1="436" y1="42" x2="436" y2="{h - 22}" stroke="{t["line_dim"]}" stroke-width="1" stroke-dasharray="3 4" />

    <!-- Right side: Animated Systems Schematic Diagram -->
    <text x="454" y="56" class="mono" font-size="10.2" font-weight="700" fill="{t["muted"]}" letter-spacing="0.9">FIG 00 // RUNTIME TOPOLOGY</text>

    <!-- Slowly rotating precision drafting compass -->
    <g transform="translate(756, 54)">
      <g class="reticle">
        <circle cx="0" cy="0" r="11" fill="none" stroke="{t["line"]}" stroke-width="0.9" stroke-dasharray="3 3" />
        <line x1="-14" y1="0" x2="14" y2="0" stroke="{t["line_dim"]}" stroke-width="0.8" />
        <line x1="0" y1="-14" x2="0" y2="14" stroke="{t["line_dim"]}" stroke-width="0.8" />
        <polygon points="0,-10 2.5,-4 -2.5,-4" fill="{t["amber"]}" />
      </g>
      <circle cx="0" cy="0" r="2" fill="{t["line"]}" />
    </g>

    <!-- Orthogonal schematic wires (static base + animated signal pulses) -->
    <path d="M 526 126 L 526 150 L 574 150 L 574 172" stroke="{t["line_dim"]}" stroke-width="1.6" fill="none" />
    <path d="M 696 126 L 696 150 L 648 150 L 648 172" stroke="{t["line_dim"]}" stroke-width="1.6" fill="none" />
    <path d="M 598 96 L 624 96" stroke="{t["line_dim"]}" stroke-width="1.6" fill="none" />

    <path d="M 526 126 L 526 150 L 574 150 L 574 172" stroke="{t["line"]}" stroke-width="2" fill="none" class="bus-a" />
    <path d="M 696 126 L 696 150 L 648 150 L 648 172" stroke="{t["amber"]}" stroke-width="2" fill="none" class="bus-b" />
    <path d="M 598 96 L 624 96" stroke="{t["emerald"]}" stroke-width="2" fill="none" class="bus-a" />

    <!-- Schematic junction nodes -->
    <circle cx="526" cy="150" r="2.5" fill="{t["line"]}" />
    <circle cx="696" cy="150" r="2.5" fill="{t["amber"]}" />

    <!-- Node A: CLI / SYSTEMS -->
    <rect x="454" y="68" width="144" height="58" rx="4" fill="{t["surface"]}" />
    <path d="M 454 72 Q 454 68 458 68 L 594 68 Q 598 68 598 72 L 598 87 L 454 87 Z" fill="{t["surface2"]}" />
    <line x1="454" y1="87" x2="598" y2="87" stroke="{t["line_dim"]}" stroke-width="0.8" />
    <rect x="454" y="68" width="144" height="58" rx="4" fill="none" stroke="{t["line"]}" stroke-width="1.2" />
    <text x="464" y="81" class="mono" font-size="9.5" font-weight="700" fill="{t["line"]}">[N1] SYSTEMS</text>
    <text x="464" y="102" class="mono" font-size="10.6" fill="{t["fg"]}" font-weight="700">Go · C/C++ · Rust</text>
    <text x="464" y="117" class="mono" font-size="9.2" fill="{t["muted"]}">CLIs · FFmpeg · Linux</text>

    <!-- Node B: API / WEB -->
    <rect x="624" y="68" width="144" height="58" rx="4" fill="{t["surface"]}" />
    <path d="M 624 72 Q 624 68 628 68 L 764 68 Q 768 68 768 72 L 768 87 L 624 87 Z" fill="{t["surface2"]}" />
    <line x1="624" y1="87" x2="768" y2="87" stroke="{t["line_dim"]}" stroke-width="0.8" />
    <rect x="624" y="68" width="144" height="58" rx="4" fill="none" stroke="{t["amber"]}" stroke-width="1.2" />
    <text x="634" y="81" class="mono" font-size="9.5" font-weight="700" fill="{t["amber"]}">[N2] API &amp; WEB</text>
    <text x="634" y="102" class="mono" font-size="10.6" fill="{t["fg"]}" font-weight="700">TS · Node · Nest</text>
    <text x="634" y="117" class="mono" font-size="9.2" fill="{t["muted"]}">React · Next · GQL</text>

    <!-- Node C: DATA & CLOUD -->
    <rect x="478" y="172" width="268" height="62" rx="4" fill="{t["surface"]}" />
    <path d="M 478 176 Q 478 172 482 172 L 742 172 Q 746 172 746 176 L 746 191 L 478 191 Z" fill="{t["surface2"]}" />
    <line x1="478" y1="191" x2="746" y2="191" stroke="{t["line_dim"]}" stroke-width="0.8" />
    <rect x="478" y="172" width="268" height="62" rx="4" fill="none" stroke="{t["emerald"]}" stroke-width="1.2" />
    <text x="490" y="185" class="mono" font-size="9.5" font-weight="700" fill="{t["emerald"]}">[N3] DATA &amp; CLOUD</text>
    <text x="490" y="206" class="mono" font-size="10.5" fill="{t["fg"]}" font-weight="700">Postgres · MySQL · Mongo · Redis</text>
    <text x="490" y="222" class="mono" font-size="9.5" fill="{t["muted"]}">SQLite · GCP · AWS · Docker</text>

    <!-- Bottom-right Official CAD Title Block -->
    <rect x="454" y="262" width="318" height="58" rx="3" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2" />
    <line x1="454" y1="291" x2="772" y2="291" stroke="{t["border"]}" stroke-width="1" />
    <line x1="600" y1="262" x2="600" y2="291" stroke="{t["border"]}" stroke-width="1" />
    <line x1="698" y1="262" x2="698" y2="291" stroke="{t["border"]}" stroke-width="1" />

    <text x="464" y="280" class="mono" font-size="9.8" fill="{t["muted"]}">DWG:</text>
    <text x="498" y="280" class="mono" font-size="10" font-weight="700" fill="{t["fg"]}">RK-132457</text>
    <text x="610" y="280" class="mono" font-size="9.8" fill="{t["muted"]}">REV:</text>
    <text x="644" y="280" class="mono" font-size="10" font-weight="700" fill="{t["line"]}">2026.A</text>
    <circle cx="712" cy="276.5" r="3.2" fill="{t["emerald"]}" class="led" />
    <text x="721" y="280" class="mono" font-size="9.8" font-weight="700" fill="{t["emerald"]}">ACTIVE</text>

    <text x="464" y="310" class="mono" font-size="10" fill="{t["fg_soft"]}">@RakeshKumar132457</text>
    <text x="762" y="310" text-anchor="end" class="mono" font-size="9.8" fill="{t["muted"]}">SHEET 01 / 01</text>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{t["border"]}" stroke-width="1.2" />
</svg>
'''


def build_link(mode: str, key: str) -> str:
    t = THEMES[mode]
    meta = {
        "resume": ("DOC-01", "RESUME.PDF", t["line"], 166),
        "linkedin": ("NET-02", "LINKEDIN", t["amber"], 152),
        "email": ("MSG-03", "EMAIL", t["emerald"], 130),
    }
    code, label, accent, w = meta[key]
    h = 36
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(label)}">
  <defs>
    <clipPath id="bpl-{key}"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="5" /></clipPath>
  </defs>
  <g clip-path="url(#bpl-{key})">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["surface"]}" />
    <rect x="0" y="0" width="4.5" height="{h}" fill="{accent}" />
    <line x1="56.5" y1="6" x2="56.5" y2="{h - 6}" stroke="{t["line_dim"]}" stroke-width="0.9" stroke-dasharray="2 2" />
    <text x="31" y="22" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{accent}">{code}</text>
    <text x="66" y="22" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t["fg"]}">{label}</text>
    <text x="{w - 12}" y="22" text-anchor="end" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t["muted"]}">↗</text>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="5" fill="none" stroke="{t["border"]}" stroke-width="1.1" />
</svg>
'''


def _mini_schematic(key: str, accent: str, t: dict) -> str:
    """Bespoke 58x44 technical wireframe thumbnail inside each blueprint project plate."""
    if key == "clipforge":
        return f'''
      <rect x="318" y="42" width="60" height="44" rx="3" fill="{t["surface2"]}" stroke="{t["line_dim"]}" stroke-width="0.9" />
      <rect x="324" y="50" width="22" height="14" rx="1.5" fill="none" stroke="{accent}" stroke-width="1.1" />
      <polygon points="332,54 332,60 338,57" fill="{accent}" />
      <line x1="349" y1="57" x2="358" y2="57" stroke="{t["muted"]}" stroke-width="1" />
      <rect x="360" y="52" width="12" height="10" rx="1.5" fill="none" stroke="{t["emerald"]}" stroke-width="1.1" />
      <path d="M 324 76 L 332 71 L 340 78 L 350 69 L 360 75 L 372 72" stroke="{accent}" stroke-width="1.1" fill="none" />'''
    if key == "dotfiles":
        return f'''
      <rect x="318" y="42" width="60" height="44" rx="3" fill="{t["surface2"]}" stroke="{t["line_dim"]}" stroke-width="0.9" />
      <rect x="323" y="47" width="26" height="34" rx="1.5" fill="none" stroke="{accent}" stroke-width="1.1" />
      <rect x="352" y="47" width="21" height="16" rx="1.5" fill="none" stroke="{t["line"]}" stroke-width="1" />
      <rect x="352" y="65" width="21" height="16" rx="1.5" fill="none" stroke="{t["emerald"]}" stroke-width="1" />
      <line x1="327" y1="54" x2="343" y2="54" stroke="{accent}" stroke-width="1" />
      <line x1="327" y1="60" x2="339" y2="60" stroke="{t["muted"]}" stroke-width="1" />
      <line x1="327" y1="66" x2="344" y2="66" stroke="{t["muted"]}" stroke-width="1" />'''
    if key == "goapp":
        return f'''
      <rect x="318" y="42" width="60" height="44" rx="3" fill="{t["surface2"]}" stroke="{t["line_dim"]}" stroke-width="0.9" />
      <rect x="325" y="48" width="46" height="8" rx="1.5" fill="none" stroke="{accent}" stroke-width="1.1" />
      <rect x="325" y="60" width="46" height="8" rx="1.5" fill="none" stroke="{t["amber"]}" stroke-width="1.1" />
      <rect x="325" y="72" width="46" height="8" rx="1.5" fill="none" stroke="{t["emerald"]}" stroke-width="1.1" />'''
    return f'''
      <rect x="318" y="42" width="60" height="44" rx="3" fill="{t["surface2"]}" stroke="{t["line_dim"]}" stroke-width="0.9" />
      <rect x="325" y="68" width="8" height="12" fill="{accent}" opacity="0.65" />
      <rect x="336" y="61" width="8" height="19" fill="{accent}" opacity="0.85" />
      <rect x="347" y="54" width="8" height="26" fill="{t["emerald"]}" opacity="0.85" />
      <rect x="358" y="48" width="8" height="32" fill="{t["line"]}" />'''


def build_card(mode: str, idx: int) -> str:
    t = THEMES[mode]
    p = PROJECTS[idx]
    accents = [t["line"], t["violet"], t["emerald"], t["amber"]]
    accent = accents[idx]
    w, h = 394, 134
    fig = f"FIG 0{idx + 1}"
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(p["name"])}: {esc(p["compact1"])} {esc(p["compact2"])}">
  <defs>
    <clipPath id="bpc-{idx}"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" /></clipPath>
    <pattern id="bpg-{idx}" width="16" height="16" patternUnits="userSpaceOnUse">
      <path d="M 16 0 L 0 0 0 16" fill="none" stroke="{t["grid_sm"]}" stroke-width="0.6" />
    </pattern>
  </defs>
  <g clip-path="url(#bpc-{idx})">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["bg"]}" />
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#bpg-{idx})" />
    <rect x="0" y="0" width="{w}" height="31" fill="{t["surface"]}" />
    <line x1="0" y1="31.5" x2="{w}" y2="31.5" stroke="{t["border"]}" stroke-width="1" />
    <rect x="0" y="0" width="4" height="{h}" fill="{accent}" />

    <text x="16" y="20" font-family="{MONO}" font-size="10.2" font-weight="700" fill="{accent}">{fig}</text>
    <text x="66" y="20" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{t["fg"]}">{esc(p["name"])}</text>
    <text x="{w - 14}" y="20" text-anchor="end" font-family="{MONO}" font-size="9.8" font-weight="700" fill="{t["muted"]}">{esc(p["tag"])}</text>

    <text x="16" y="56" font-family="{SANS}" font-size="12.2" fill="{t["fg_soft"]}">{esc(p["compact1"])}</text>
    <text x="16" y="75" font-family="{SANS}" font-size="12.2" fill="{t["muted"]}">{esc(p["compact2"])}</text>

    {_mini_schematic(p["key"], accent, t)}

    <line x1="16" y1="98.5" x2="{w - 14}" y2="98.5" stroke="{t["line_dim"]}" stroke-width="0.8" stroke-dasharray="3 3" />
    <circle cx="21" cy="115" r="3" fill="{accent}" />
    <text x="31" y="119" font-family="{MONO}" font-size="10.8" fill="{t["fg_soft"]}">{esc(p["stack"])}</text>
    <text x="{w - 14}" y="119" text-anchor="end" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{accent}">SPEC ↗</text>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" fill="none" stroke="{t["border"]}" stroke-width="1.1" />
</svg>
'''


def build_stack(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 124
    col_w = 192
    cols = []
    accents = [t["line"], t["amber"], t["violet"], t["emerald"]]
    for i, g in enumerate(STACK_4COL):
        x0 = 16 + i * col_w
        if i > 0:
            cols.append(f'<line x1="{x0 - 8}" y1="36" x2="{x0 - 8}" y2="{h - 12}" stroke="{t["line_dim"]}" stroke-width="0.8" stroke-dasharray="2 3" />')
        cols.append(f'<text x="{x0}" y="52" font-family="{MONO}" font-size="10" font-weight="700" fill="{accents[i]}">{g["num"]} // {esc(g["title"].upper())}</text>')
        for j, line in enumerate(g["lines"]):
            cols.append(f'<text x="{x0}" y="{73 + j * 18}" font-family="{SANS}" font-size="11.4" fill="{t["fg_soft"]}">{esc(line)}</text>')

    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Technical Bill of Materials: Languages, Backend, Frontend, Data and Cloud">
  <defs>
    <clipPath id="bp-bom"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" /></clipPath>
  </defs>
  <g clip-path="url(#bp-bom)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["bg"]}" />
    <rect x="0" y="0" width="{w}" height="30" fill="{t["surface"]}" />
    <line x1="0" y1="30.5" x2="{w}" y2="30.5" stroke="{t["border"]}" stroke-width="1" />
    <text x="16" y="19" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["line"]}">BILL OF MATERIALS // FULL TOOLCHAIN</text>
    <text x="{w - 16}" y="19" text-anchor="end" font-family="{MONO}" font-size="10" fill="{t["muted"]}">LINUX · NEOVIM 0.12 · TMUX · ZSH</text>
    {"".join(cols)}
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" fill="none" stroke="{t["border"]}" stroke-width="1.1" />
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
