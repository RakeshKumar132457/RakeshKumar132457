"""Style 7: Neobrutalist Pop Zine — Gumroad × Figma Config energy with thick borders, hard shadows & sticker badges."""

from common import MONO, SANS, PROJECTS, STACK_4COL, StyleSpec, esc

SPEC = StyleSpec(
    id="neobrutal",
    num=7,
    name="Neobrutalist Pop Zine",
    tagline="Thick crisp borders, hard offset drop shadows, tilted sticker card & spinning starburst",
    description="High-energy modern web neobrutalism inspired by Gumroad & Figma Config. Chunky borders, solid offset drop shadows, vivid pop color headers with guaranteed dark-ink contrast, a tilted 'Now Shipping' sticker badge, and bold zine cards.",
    vibe_tags=["Neobrutalism", "Pop Zine", "Hard Shadows", "Bold & Playful"],
    swatch=["#fde047", "#38bdf8", "#111318"],
    hero_width=800,
    link_height=42,
    card_width=394,
    has_stack=True,
    stack_width=800,
)

THEMES = {
    "dark": {
        "bg": "#151a22",
        "surface": "#1c232e",
        "border": "#f0f6fc",
        "shadow": "#facc15",
        "shadow_sub": "#05070a",
        "fg": "#f8fafc",
        "fg_soft": "#d4dde8",
        "muted": "#9aa8ba",
        "ink": "#111318",
        "yellow": "#facc15",
        "cyan": "#38bdf8",
        "cyan_txt": "#38bdf8",
        "lime": "#a3e635",
        "violet": "#c084fc",
        "pink": "#fb7185",
        "pink_txt": "#fb7185",
        "shadow_txt": "#38bdf8",
    },
    "light": {
        "bg": "#fffdf7",
        "surface": "#ffffff",
        "border": "#111318",
        "shadow": "#111318",
        "shadow_sub": "#111318",
        "fg": "#111318",
        "fg_soft": "#242933",
        "muted": "#4b5563",
        "ink": "#111318",
        "yellow": "#fde047",
        "cyan": "#7dd3fc",
        "cyan_txt": "#0369a1",
        "lime": "#86efac",
        "violet": "#d8b4fe",
        "pink": "#fda4af",
        "pink_txt": "#be123c",
        "shadow_txt": "#38bdf8",
    },
}


def _starburst(cx: float, cy: float, r_out: float, r_in: float, points: int = 10) -> str:
    import math
    coords = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        ang = (math.pi * i) / points
        coords.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    return " ".join(coords)


def build_hero(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 354
    cw, ch = w - 8, h - 8
    star_pts = _starburst(0, 0, 22, 12, 10)
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rakesh Kumar — Neobrutalist Pop Zine Profile">
  <style>
    .mono {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
    @keyframes spinStar {{
      from {{ transform: rotate(0deg); }}
      to   {{ transform: rotate(360deg); }}
    }}
    .star {{ transform-origin: 0px 0px; animation: spinStar 14s linear infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .star {{ animation: none !important; }}
    }}
  </style>

  <defs>
    <clipPath id="nb-clip"><rect x="1.25" y="1.25" width="{cw - 2.5}" height="{ch - 2.5}" rx="10" /></clipPath>
    <clipPath id="nb-phil"><rect x="30" y="264" width="474" height="44" rx="7" /></clipPath>
    <pattern id="nb-dots" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="8" cy="8" r="1" fill="{t["border"]}" opacity="0.12" />
    </pattern>
  </defs>

  <!-- Hard offset brutalist shadow -->
  <rect x="7" y="7" width="{cw}" height="{ch}" rx="10" fill="{t["shadow"]}" />

  <g clip-path="url(#nb-clip)">
    <rect x="0" y="0" width="{cw}" height="{ch}" fill="{t["bg"]}" />
    <rect x="0" y="38" width="{cw}" height="{ch - 38}" fill="url(#nb-dots)" />

    <!-- Top pop ticker banner -->
    <rect x="0" y="0" width="{cw}" height="38" fill="{t["yellow"]}" />
    <line x1="0" y1="38" x2="{cw}" y2="38" stroke="{t["border"]}" stroke-width="2.5" />
    <text x="20" y="24" class="mono" font-size="11.2" font-weight="800" fill="{t["ink"]}">★ FULL-STACK &amp; BACKEND SYSTEMS<tspan dx="10">//</tspan><tspan dx="10">LOCAL-FIRST CRAFT</tspan></text>
    <text x="{cw - 20}" y="24" text-anchor="end" class="mono" font-size="11" font-weight="800" fill="{t["ink"]}">@RAKESHKUMAR132457</text>

    <!-- Bold chunky display name with offset accent duplicate -->
    <text x="33" y="114" class="sans" font-size="46" font-weight="900" fill="{t["shadow_txt"]}" letter-spacing="-0.8" aria-hidden="true">RAKESH KUMAR</text>
    <text x="30" y="111" class="sans" font-size="46" font-weight="900" fill="{t["fg"]}" letter-spacing="-0.8">RAKESH KUMAR</text>

    <!-- Punchy readable intro -->
    <text x="30" y="148" class="sans" font-size="14.5" font-weight="700" fill="{t["fg"]}">Building resilient APIs, pipelines &amp; single-binary CLIs.</text>
    <text x="30" y="172" class="sans" font-size="13.2" fill="{t["muted"]}">Linux workstation powered by Neovim 0.12, tmux, Zsh &amp; GNU Stow.</text>

    <!-- 3 vibrant bordered mini-stickers with hard shadows -->
    <g>
      <rect x="33" y="201" width="146" height="32" rx="6" fill="{t["shadow_sub"]}" />
      <rect x="30" y="198" width="146" height="32" rx="6" fill="{t["cyan"]}" stroke="{t["border"]}" stroke-width="2" />
      <text x="103" y="218" text-anchor="middle" class="mono" font-size="11" font-weight="800" fill="{t["ink"]}">GO · C/C++ · RUST</text>

      <rect x="193" y="201" width="146" height="32" rx="6" fill="{t["shadow_sub"]}" />
      <rect x="190" y="198" width="146" height="32" rx="6" fill="{t["violet"]}" stroke="{t["border"]}" stroke-width="2" />
      <text x="263" y="218" text-anchor="middle" class="mono" font-size="11" font-weight="800" fill="{t["ink"]}">TS · NODE · REACT</text>

      <rect x="353" y="201" width="154" height="32" rx="6" fill="{t["shadow_sub"]}" />
      <rect x="350" y="198" width="154" height="32" rx="6" fill="{t["lime"]}" stroke="{t["border"]}" stroke-width="2" />
      <text x="427" y="218" text-anchor="middle" class="mono" font-size="11" font-weight="800" fill="{t["ink"]}">PG · REDIS · DOCKER</text>
    </g>

    <!-- Bottom bold tagline bar -->
    <g clip-path="url(#nb-phil)">
      <rect x="30" y="264" width="474" height="44" fill="{t["surface"]}" />
      <rect x="30" y="264" width="12" height="44" fill="{t["pink"]}" />
      <line x1="42" y1="264" x2="42" y2="308" stroke="{t["border"]}" stroke-width="1.6" />
    </g>
    <rect x="30" y="264" width="474" height="44" rx="7" fill="none" stroke="{t["border"]}" stroke-width="2" />
    <text x="54" y="283" class="mono" font-size="10.2" font-weight="800" fill="{t["pink_txt"]}">PHILOSOPHY</text>
    <text x="54" y="299" class="sans" font-size="12.2" font-weight="700" fill="{t["fg_soft"]}">Fast local tools, clean systems, zero filler.</text>

    <!-- Right tilted brutalist "NOW SHIPPING" sticker card -->
    <g transform="translate(550, 74) rotate(-3)">
      <rect x="6" y="6" width="208" height="218" rx="9" fill="{t["shadow_sub"]}" />
      <rect x="0" y="0" width="208" height="218" rx="9" fill="{t["pink"]}" stroke="{t["border"]}" stroke-width="2.4" />
      <rect x="12" y="12" width="184" height="194" rx="5" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.8" />

      <!-- Spinning starburst badge -->
      <g transform="translate(166, 42)">
        <polygon points="{star_pts}" fill="{t["yellow"]}" stroke="{t["border"]}" stroke-width="1.6" class="star" />
        <text x="0" y="4" text-anchor="middle" class="mono" font-size="9.5" font-weight="900" fill="{t["ink"]}">GO</text>
      </g>

      <rect x="22" y="24" width="108" height="20" rx="4" fill="{t["yellow"]}" stroke="{t["border"]}" stroke-width="1.4" />
      <text x="76" y="37.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="900" fill="{t["ink"]}">NOW SHIPPING</text>

      <text x="22" y="88" class="sans" font-size="26" font-weight="900" fill="{t["fg"]}" letter-spacing="-0.5">clipforge</text>
      <text x="22" y="112" class="mono" font-size="10.8" font-weight="700" fill="{t["cyan_txt"]}">Go + FFmpeg + SQLite</text>

      <line x1="22" y1="126" x2="186" y2="126" stroke="{t["border"]}" stroke-width="1.5" stroke-dasharray="4 3" />

      <text x="22" y="148" class="sans" font-size="11.8" font-weight="600" fill="{t["fg_soft"]}">Single-binary video CLI</text>
      <text x="22" y="165" class="sans" font-size="11.8" fill="{t["muted"]}">&amp; local browser studio</text>

      <rect x="22" y="177" width="164" height="20" rx="4" fill="{t["lime"]}" stroke="{t["border"]}" stroke-width="1.4" />
      <text x="104" y="190.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="900" fill="{t["ink"]}">TRIM · MERGE · GIF</text>
    </g>
  </g>

  <rect x="1.25" y="1.25" width="{cw - 2.5}" height="{ch - 2.5}" rx="10" fill="none" stroke="{t["border"]}" stroke-width="2.5" />
</svg>
'''


def build_link(mode: str, key: str) -> str:
    t = THEMES[mode]
    meta = {
        "resume": ("RESUME.PDF →", t["yellow"], 156),
        "linkedin": ("LINKEDIN →", t["cyan"], 140),
        "email": ("EMAIL ME →", t["lime"], 136),
    }
    label, fill, w = meta[key]
    h = 42
    bw, bh = w - 5, h - 5
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(label)}">
  <rect x="5" y="5" width="{bw}" height="{bh}" rx="7" fill="{t["shadow_sub"]}" />
  <rect x="1.2" y="1.2" width="{bw - 2.4}" height="{bh - 2.4}" rx="7" fill="{fill}" stroke="{t["border"]}" stroke-width="2.2" />
  <text x="{bw / 2}" y="23" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="900" fill="{t["ink"]}">{label}</text>
</svg>
'''


def build_card(mode: str, idx: int) -> str:
    t = THEMES[mode]
    p = PROJECTS[idx]
    headers = [t["cyan"], t["violet"], t["lime"], t["yellow"]]
    hdr = headers[idx]
    w, h = 394, 142
    cw, ch = w - 6, h - 6
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(p["name"])}: {esc(p["line1"])} {esc(p["line2"])}">
  <defs>
    <clipPath id="nbc-{idx}"><rect x="1.2" y="1.2" width="{cw - 2.4}" height="{ch - 2.4}" rx="8" /></clipPath>
  </defs>
  <rect x="6" y="6" width="{cw}" height="{ch}" rx="8" fill="{hdr if mode == 'dark' else t['shadow']}" />
  <g clip-path="url(#nbc-{idx})">
    <rect x="0" y="0" width="{cw}" height="{ch}" fill="{t["bg"]}" />
    <rect x="0" y="0" width="{cw}" height="35" fill="{hdr}" />
    <line x1="0" y1="35" x2="{cw}" y2="35" stroke="{t["border"]}" stroke-width="2.2" />

    <text x="14" y="23" font-family="{MONO}" font-size="11" font-weight="900" fill="{t["ink"]}">0{idx + 1}</text>
    <text x="38" y="23.5" font-family="{SANS}" font-size="15.5" font-weight="900" fill="{t["ink"]}">{esc(p["name"])}</text>
    <text x="{cw - 14}" y="22.5" text-anchor="end" font-family="{MONO}" font-size="9.8" font-weight="900" fill="{t["ink"]}">{esc(p["short_tag"])}</text>

    <text x="15" y="62" font-family="{SANS}" font-size="12.4" font-weight="600" fill="{t["fg"]}">{esc(p["line1"])}</text>
    <text x="15" y="81" font-family="{SANS}" font-size="12.4" fill="{t["muted"]}">{esc(p["line2"])}</text>

    <line x1="15" y1="100" x2="{cw - 15}" y2="100" stroke="{t["border"]}" stroke-width="1.3" stroke-dasharray="4 3" opacity="0.45" />
    <text x="15" y="121" font-family="{MONO}" font-size="10.6" font-weight="700" fill="{t["fg_soft"]}">{esc(p["stack"])}</text>
    <rect x="{cw - 76}" y="106" width="62" height="20" rx="4" fill="{hdr}" stroke="{t["border"]}" stroke-width="1.4" />
    <text x="{cw - 45}" y="119.5" text-anchor="middle" font-family="{MONO}" font-size="9.6" font-weight="900" fill="{t["ink"]}">OPEN ↗</text>
  </g>
  <rect x="1.2" y="1.2" width="{cw - 2.4}" height="{ch - 2.4}" rx="8" fill="none" stroke="{t["border"]}" stroke-width="2.2" />
</svg>
'''


def build_stack(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 130
    cw, ch = w - 6, h - 6
    colors = [t["cyan"], t["pink"], t["violet"], t["lime"]]
    col_w = 192
    blocks = []
    for i, g in enumerate(STACK_4COL):
        x0 = 14 + i * col_w
        bw = 182
        blocks.append(
            f'<rect x="{x0}" y="14" width="{bw}" height="{ch - 28}" rx="6" fill="{t["surface"]}" />'
            f'<path d="M {x0} 20 Q {x0} 14 {x0 + 6} 14 L {x0 + bw - 6} 14 Q {x0 + bw} 14 {x0 + bw} 20 L {x0 + bw} 38 L {x0} 38 Z" fill="{colors[i]}" />'
            f'<line x1="{x0}" y1="38" x2="{x0 + bw}" y2="38" stroke="{t["border"]}" stroke-width="1.8" />'
            f'<rect x="{x0}" y="14" width="{bw}" height="{ch - 28}" rx="6" fill="none" stroke="{t["border"]}" stroke-width="1.8" />'
            f'<text x="{x0 + 10}" y="30" font-family="{MONO}" font-size="10.2" font-weight="900" fill="{t["ink"]}">{esc(g["title"].upper())}</text>'
        )
        for j, line in enumerate(g["lines"]):
            blocks.append(f'<text x="{x0 + 9}" y="{56 + j * 17}" font-family="{SANS}" font-size="10.4" font-weight="600" fill="{t["fg_soft"]}">{esc(line)}</text>')

    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Neobrutalist Tech Stack Matrix">
  <rect x="6" y="6" width="{cw}" height="{ch}" rx="8" fill="{t["shadow"]}" />
  <rect x="1.2" y="1.2" width="{cw - 2.4}" height="{ch - 2.4}" rx="8" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="2.2" />
  {"".join(blocks)}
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
