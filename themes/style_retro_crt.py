"""Style 3: Retro CRT / Classic Unix Workstation — Phosphor terminal + 90s SPARC/Amiga desktop + live oscilloscope."""

from common import MONO, SANS, PROJECTS, STACK_2X2, StyleSpec, esc

SPEC = StyleSpec(
    id="retro-crt",
    num=3,
    name="Retro CRT / Unix Workstation",
    tagline="Phosphor scan beam, classic striped OS titlebar, live sine oscilloscope & 3.5\" floppy disk cards",
    description="Channels classic 90s Unix & Amiga workstations in dark phosphor emerald/amber and warm retro-Macintosh platinum in light mode. Features hard-offset shadows, animated oscilloscope waveform, hardware F-key links, and diskette project cards.",
    vibe_tags=["Retro Unix OS", "Phosphor CRT", "Live Oscilloscope", "Floppy Disk Cards"],
    swatch=["#0d151c", "#34d399", "#fbbf24"],
    hero_width=800,
    link_height=38,
    card_width=394,
    has_stack=True,
    stack_width=800,
)

THEMES = {
    "dark": {
        "bg": "#090d12",
        "screen": "#0d151d",
        "chrome": "#172330",
        "chrome_hi": "#203042",
        "border": "#365169",
        "shadow": "#030508",
        "scan": "#34d399",
        "fg": "#e2faee",
        "fg_soft": "#b6d8cc",
        "muted": "#7294a6",
        "green": "#34d399",
        "amber": "#fbbf24",
        "cyan": "#22d3ee",
        "pink": "#f472b6",
        "ink_on_hi": "#091017",
    },
    "light": {
        "bg": "#efeae0",
        "screen": "#fbf9f2",
        "chrome": "#e8e3d5",
        "chrome_hi": "#d8d1be",
        "border": "#222320",
        "shadow": "#222320",
        "scan": "#0a5c55",
        "fg": "#181917",
        "fg_soft": "#2f312c",
        "muted": "#4e4d45",
        "green": "#0a5c55",
        "amber": "#8a3d06",
        "cyan": "#075985",
        "pink": "#9d174d",
        "ink_on_hi": "#ffffff",
    },
}


def build_hero(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 358
    fw, fh = w - 6, h - 6
    # Classic retro titlebar pinstripes
    stripes = "".join(
        f'<line x1="68" y1="{9 + i * 4}" x2="{fw - 68}" y2="{9 + i * 4}" stroke="{t["border"]}" stroke-width="1" opacity="0.55" />'
        for i in range(4)
    )
    # 2 cycles of smooth sine wave (width 228 * 2 = 456) for seamless scrolling oscilloscope
    wave_a = (
        "M 0 36 "
        "C 19 8, 38 8, 57 36 C 76 64, 95 64, 114 36 "
        "C 133 8, 152 8, 171 36 C 190 64, 209 64, 228 36 "
        "C 247 8, 266 8, 285 36 C 304 64, 323 64, 342 36 "
        "C 361 8, 380 8, 399 36 C 418 64, 437 64, 456 36"
    )
    wave_b = (
        "M 0 36 "
        "C 28 56, 56 16, 84 36 C 112 56, 140 16, 168 36 "
        "C 196 56, 224 16, 252 36 C 280 56, 308 16, 336 36 "
        "C 364 56, 392 16, 420 36 C 448 56, 476 16, 504 36"
    )
    scan_op = "0.055" if mode == "dark" else "0.025"

    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rakesh Kumar — Retro CRT Unix Workstation">
  <style>
    .mono {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
    @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    @keyframes scanBeam {{
      0%   {{ transform: translateY(-24px); opacity: 0; }}
      12%  {{ opacity: 0.14; }}
      88%  {{ opacity: 0.14; }}
      100% {{ transform: translateY(300px); opacity: 0; }}
    }}
    @keyframes waveShiftA {{
      from {{ transform: translateX(0px); }}
      to   {{ transform: translateX(-114px); }}
    }}
    @keyframes waveShiftB {{
      from {{ transform: translateX(0px); }}
      to   {{ transform: translateX(-168px); }}
    }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
    .cur   {{ animation: blink 1s step-end infinite; }}
    .beam  {{ animation: scanBeam 6.5s linear infinite; }}
    .wa    {{ animation: waveShiftA 2.6s linear infinite; }}
    .wb    {{ animation: waveShiftB 4.1s linear infinite; }}
    .led   {{ animation: pulse 2.2s ease-in-out infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .cur, .beam, .wa, .wb, .led {{ animation: none !important; }}
    }}
  </style>

  <defs>
    <clipPath id="crt-win"><rect x="1" y="1" width="{fw - 2}" height="{fh - 2}" rx="6" /></clipPath>
    <clipPath id="crt-scope"><rect x="520" y="92" width="244" height="84" rx="4" /></clipPath>
    <pattern id="crt-lines" width="4" height="4" patternUnits="userSpaceOnUse">
      <line x1="0" y1="2" x2="4" y2="2" stroke="{t["scan"]}" stroke-width="1" opacity="{scan_op}" />
    </pattern>
    <linearGradient id="beam-grad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{t["scan"]}" stop-opacity="0" />
      <stop offset="50%" stop-color="{t["scan"]}" stop-opacity="0.85" />
      <stop offset="100%" stop-color="{t["scan"]}" stop-opacity="0" />
    </linearGradient>
  </defs>

  <!-- Retro hard-offset window shadow -->
  <rect x="6" y="6" width="{fw}" height="{fh}" rx="6" fill="{t["shadow"]}" />

  <g clip-path="url(#crt-win)">
    <rect x="0" y="0" width="{fw}" height="{fh}" fill="{t["screen"]}" />
    <rect x="0" y="30" width="{fw}" height="{fh - 58}" fill="url(#crt-lines)" />

    <!-- Subtle phosphor CRT scanline beam -->
    <rect x="0" y="32" width="{fw}" height="24" fill="url(#beam-grad)" class="beam" />

    <!-- Classic striped OS title bar -->
    <rect x="0" y="0" width="{fw}" height="30" fill="{t["chrome"]}" />
    <line x1="0" y1="30.5" x2="{fw}" y2="30.5" stroke="{t["border"]}" stroke-width="1.5" />
    {stripes}

    <!-- Left retro square window controls -->
    <rect x="12" y="7" width="16" height="16" rx="2" fill="{t["screen"]}" stroke="{t["border"]}" stroke-width="1.2" />
    <line x1="16" y1="15" x2="24" y2="15" stroke="{t["fg"]}" stroke-width="1.5" />
    <rect x="34" y="7" width="16" height="16" rx="2" fill="{t["screen"]}" stroke="{t["border"]}" stroke-width="1.2" />
    <rect x="38" y="11" width="8" height="8" fill="none" stroke="{t["fg"]}" stroke-width="1.3" />

    <!-- Centered window title plaque -->
    <rect x="240" y="5" width="314" height="20" rx="2" fill="{t["chrome"]}" />
    <text x="397" y="19" text-anchor="middle" class="mono" font-size="11.2" font-weight="700" fill="{t["fg"]}">RAKESH_OS // WORKSTATION v0.12</text>

    <!-- Right LED indicator -->
    <circle cx="{fw - 22}" cy="15" r="4" fill="{t["green"]}" class="led" />

    <!-- Left terminal boot readout -->
    <rect x="22" y="48" width="46" height="44" rx="4" fill="{t["chrome"]}" stroke="{t["green"]}" stroke-width="1.5" />
    <text x="45" y="76" text-anchor="middle" class="mono" font-size="20" font-weight="800" fill="{t["green"]}">RK</text>

    <text x="82" y="69" class="mono" font-size="23" font-weight="800" fill="{t["fg"]}" letter-spacing="0.8">RAKESH KUMAR</text>
    <text x="82" y="89" class="mono" font-size="12" font-weight="700" fill="{t["amber"]}">Full-Stack &amp; Backend Systems Engineer</text>

    <line x1="22" y1="106" x2="494" y2="106" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="4 3" />

    <!-- Boot sequence status lines (explicit columns so browsers never collapse spacing) -->
    <g class="mono" font-size="11.6">
      <text x="22" y="131" fill="{t["green"]}" font-weight="700">[ OK ]</text>
      <text x="76" y="131" fill="{t["cyan"]}" font-weight="700">FOCUS</text>
      <text x="130" y="131" fill="{t["fg_soft"]}">APIs · Pipelines · Single-Binary CLIs</text>

      <text x="22" y="156" fill="{t["green"]}" font-weight="700">[ OK ]</text>
      <text x="76" y="156" fill="{t["cyan"]}" font-weight="700">CRAFT</text>
      <text x="130" y="156" fill="{t["fg_soft"]}">Fast local tools, clean architecture</text>

      <text x="22" y="181" fill="{t["green"]}" font-weight="700">[ OK ]</text>
      <text x="76" y="181" fill="{t["cyan"]}" font-weight="700">SHELL</text>
      <text x="130" y="181" fill="{t["fg_soft"]}">Neovim 0.12 · tmux · Zsh · GNU Stow</text>

      <text x="22" y="206" fill="{t["green"]}" font-weight="700">[ OK ]</text>
      <text x="76" y="206" fill="{t["cyan"]}" font-weight="700">CORE</text>
      <text x="130" y="206" fill="{t["fg_soft"]}">Go · TS · C/C++ · Rust · SQL · Linux</text>

      <text x="22" y="231" fill="{t["amber"]}" font-weight="700">[RUN ]</text>
      <text x="76" y="231" fill="{t["pink"]}" font-weight="700">BUILD</text>
      <text x="130" y="231" fill="{t["fg"]}">clipforge — Go + FFmpeg video studio</text>
    </g>

    <!-- Classic unix shell prompt with font-invariant inline blinking block cursor -->
    <rect x="22" y="256" width="472" height="36" rx="4" fill="{t["chrome"]}" stroke="{t["border"]}" stroke-width="1" />
    <text x="34" y="278" class="mono" font-size="12"><tspan fill="{t["green"]}" font-weight="700">rakesh@unix</tspan><tspan fill="{t["muted"]}">:</tspan><tspan fill="{t["cyan"]}" font-weight="700">~/code</tspan><tspan fill="{t["fg"]}">$ clipforge doctor </tspan><tspan fill="{t["green"]}" class="cur">█</tspan></text>

    <!-- Right Phosphor Oscilloscope Monitor -->
    <rect x="512" y="48" width="260" height="244" rx="5" fill="{t["chrome"]}" stroke="{t["border"]}" stroke-width="1.3" />
    <text x="524" y="69" class="mono" font-size="10.2" font-weight="700" fill="{t["amber"]}">CRT-SCOPE // LIVE SIGNAL</text>
    <text x="760" y="69" text-anchor="end" class="mono" font-size="10" fill="{t["green"]}">60 Hz</text>
    <line x1="512" y1="78" x2="772" y2="78" stroke="{t["border"]}" stroke-width="1" />

    <!-- Scope screen -->
    <rect x="520" y="92" width="244" height="84" rx="4" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1" />
    <line x1="520" y1="134" x2="764" y2="134" stroke="{t["border"]}" stroke-width="0.7" stroke-dasharray="3 3" />
    <line x1="642" y1="92" x2="642" y2="176" stroke="{t["border"]}" stroke-width="0.7" stroke-dasharray="3 3" />
    <g clip-path="url(#crt-scope)">
      <g transform="translate(520, 98)">
        <path d="{wave_b}" stroke="{t["cyan"]}" stroke-width="1.5" fill="none" opacity="0.6" class="wb" />
        <path d="{wave_a}" stroke="{t["green"]}" stroke-width="2.1" fill="none" class="wa" />
      </g>
    </g>

    <!-- Hardware telemetry meters under scope -->
    <text x="524" y="200" class="mono" font-size="10" fill="{t["muted"]}">SYSTEMS</text>
    <rect x="592" y="191" width="168" height="10" rx="2" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="0.8" />
    <rect x="594" y="193" width="144" height="6" rx="1" fill="{t["green"]}" />

    <text x="524" y="224" class="mono" font-size="10" fill="{t["muted"]}">BACKEND</text>
    <rect x="592" y="215" width="168" height="10" rx="2" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="0.8" />
    <rect x="594" y="217" width="152" height="6" rx="1" fill="{t["cyan"]}" />

    <text x="524" y="248" class="mono" font-size="10" fill="{t["muted"]}">CLI/DEV</text>
    <rect x="592" y="239" width="168" height="10" rx="2" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="0.8" />
    <rect x="594" y="241" width="136" height="6" rx="1" fill="{t["amber"]}" />

    <text x="524" y="276" class="mono" font-size="10" fill="{t["fg_soft"]}">@RakeshKumar132457</text>
    <text x="760" y="276" text-anchor="end" class="mono" font-size="10" font-weight="700" fill="{t["green"]}">ONLINE</text>

    <!-- Bottom classic function key bar -->
    <rect x="0" y="{fh - 28}" width="{fw}" height="28" fill="{t["chrome"]}" />
    <line x1="0" y1="{fh - 28.5}" x2="{fw}" y2="{fh - 28.5}" stroke="{t["border"]}" stroke-width="1.2" />
    <text x="16" y="{fh - 10}" class="mono" font-size="10.5"><tspan fill="{t["amber"]}" font-weight="700">F1</tspan><tspan fill="{t["fg_soft"]}">:RESUME</tspan></text>
    <text x="108" y="{fh - 10}" class="mono" font-size="10.5"><tspan fill="{t["cyan"]}" font-weight="700">F2</tspan><tspan fill="{t["fg_soft"]}">:LINKEDIN</tspan></text>
    <text x="214" y="{fh - 10}" class="mono" font-size="10.5"><tspan fill="{t["green"]}" font-weight="700">F3</tspan><tspan fill="{t["fg_soft"]}">:EMAIL</tspan></text>
    <text x="{fw - 16}" y="{fh - 10}" text-anchor="end" class="mono" font-size="10.2" fill="{t["muted"]}">LINUX · ZERO BLOAT · LOCAL FIRST</text>
  </g>

  <rect x="0.75" y="0.75" width="{fw - 1.5}" height="{fh - 1.5}" rx="6" fill="none" stroke="{t["border"]}" stroke-width="1.5" />
</svg>
'''


def build_link(mode: str, key: str) -> str:
    t = THEMES[mode]
    meta = {
        "resume": ("F1", "RESUME.PDF", t["amber"], 154),
        "linkedin": ("F2", "LINKEDIN", t["cyan"], 140),
        "email": ("F3", "EMAIL", t["green"], 118),
    }
    fkey, label, accent, w = meta[key]
    h = 38
    bw, bh = w - 4, h - 4
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(label)}">
  <rect x="4" y="4" width="{bw}" height="{bh}" rx="4" fill="{t["shadow"]}" />
  <rect x="0.75" y="0.75" width="{bw - 1.5}" height="{bh - 1.5}" rx="4" fill="{t["chrome"]}" stroke="{t["border"]}" stroke-width="1.4" />
  <rect x="6" y="6" width="28" height="22" rx="2.5" fill="{accent}" />
  <text x="20" y="21" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="800" fill="{t["ink_on_hi"]}">{fkey}</text>
  <text x="44" y="21.5" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t["fg"]}">{label}</text>
</svg>
'''


def build_card(mode: str, idx: int) -> str:
    t = THEMES[mode]
    p = PROJECTS[idx]
    accents = [t["green"], t["pink"], t["cyan"], t["amber"]]
    files = ["CLIPFORGE.BIN", "DOTFILES.TAR", "GO-APP.MOD", "QUIZ-DRIVE.TS"]
    accent = accents[idx]
    w, h = 394, 134
    cw, ch = w - 5, h - 5
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(p["name"])}: {esc(p["line1"])} {esc(p["line2"])}">
  <defs>
    <clipPath id="rtc-{idx}"><rect x="0.75" y="0.75" width="{cw - 1.5}" height="{ch - 1.5}" rx="5" /></clipPath>
  </defs>
  <rect x="5" y="5" width="{cw}" height="{ch}" rx="5" fill="{t["shadow"]}" />
  <g clip-path="url(#rtc-{idx})">
    <rect x="0" y="0" width="{cw}" height="{ch}" fill="{t["screen"]}" />
    <!-- Retro floppy cartridge header -->
    <rect x="0" y="0" width="{cw}" height="31" fill="{t["chrome"]}" />
    <line x1="0" y1="31.5" x2="{cw}" y2="31.5" stroke="{t["border"]}" stroke-width="1.3" />

    <!-- Metal disk shutter notch motif -->
    <rect x="12" y="6" width="64" height="19" rx="2" fill="{t["screen"]}" stroke="{t["border"]}" stroke-width="1" />
    <circle cx="21" cy="15.5" r="3" fill="{accent}" />
    <text x="30" y="19" font-family="{MONO}" font-size="9.6" font-weight="700" fill="{t["fg"]}">DSK0{idx + 1}</text>

    <text x="86" y="20" font-family="{MONO}" font-size="12" font-weight="800" fill="{t["fg"]}">{files[idx]}</text>
    <text x="{cw - 12}" y="19.5" text-anchor="end" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{accent}">{esc(p["short_tag"])}</text>

    <text x="16" y="57" font-family="{SANS}" font-size="12.3" fill="{t["fg_soft"]}">{esc(p["line1"])}</text>
    <text x="16" y="76" font-family="{SANS}" font-size="12.3" fill="{t["muted"]}">{esc(p["line2"])}</text>

    <rect x="0" y="{ch - 30}" width="{cw}" height="30" fill="{t["chrome"]}" opacity="0.72" />
    <line x1="0" y1="{ch - 30.5}" x2="{cw}" y2="{ch - 30.5}" stroke="{t["border"]}" stroke-width="1" />
    <text x="16" y="{ch - 11}" font-family="{MONO}" font-size="10.6" fill="{t["fg_soft"]}">{esc(p["stack"])}</text>
    <text x="{cw - 14}" y="{ch - 11}" text-anchor="end" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{accent}">LOAD ↗</text>
  </g>
  <rect x="0.75" y="0.75" width="{cw - 1.5}" height="{ch - 1.5}" rx="5" fill="none" stroke="{t["border"]}" stroke-width="1.4" />
</svg>
'''


def build_stack(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 152
    cw, ch = w - 5, h - 5
    accents = [t["green"], t["cyan"], t["amber"], t["pink"]]
    cells = []
    for i, g in enumerate(STACK_2X2):
        col = i % 2
        row = i // 2
        x = 18 + col * 392
        y = 48 + row * 52
        cells.append(
            f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="10.2" font-weight="800" fill="{accents[i]}">[{esc(g["code"])}]</text>'
            f'<text x="{x}" y="{y + 17}" font-family="{MONO}" font-size="10.8" fill="{t["fg"]}">{esc(g["row1"])}</text>'
            f'<text x="{x}" y="{y + 33}" font-family="{MONO}" font-size="10.4" fill="{t["muted"]}">{esc(g["row2"])}</text>'
        )

    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Retro Workstation BIOS Tech Inventory">
  <defs>
    <clipPath id="rt-st"><rect x="0.75" y="0.75" width="{cw - 1.5}" height="{ch - 1.5}" rx="5" /></clipPath>
  </defs>
  <rect x="5" y="5" width="{cw}" height="{ch}" rx="5" fill="{t["shadow"]}" />
  <g clip-path="url(#rt-st)">
    <rect x="0" y="0" width="{cw}" height="{ch}" fill="{t["screen"]}" />
    <rect x="0" y="0" width="{cw}" height="28" fill="{t["chrome"]}" />
    <line x1="0" y1="28.5" x2="{cw}" y2="28.5" stroke="{t["border"]}" stroke-width="1.2" />
    <text x="16" y="18" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["amber"]}">BIOS INVENTORY // INSTALLED TOOLCHAIN</text>
    <text x="{cw - 16}" y="18" text-anchor="end" font-family="{MONO}" font-size="10" fill="{t["green"]}">ALL MODULES OK</text>
    <line x1="398" y1="34" x2="398" y2="{ch - 8}" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="3 3" />
    <line x1="16" y1="88" x2="{cw - 16}" y2="88" stroke="{t["border"]}" stroke-width="0.8" stroke-dasharray="3 3" opacity="0.6" />
    {"".join(cells)}
  </g>
  <rect x="0.75" y="0.75" width="{cw - 1.5}" height="{ch - 1.5}" rx="5" fill="none" stroke="{t["border"]}" stroke-width="1.4" />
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
