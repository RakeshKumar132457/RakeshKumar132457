"""Style 6: Hardware PCB / Silicon Die Schematic — Matte emerald solder mask, ENIG gold vias & animated traces."""

from common import MONO, SANS, PROJECTS, STACK_4COL, StyleSpec, esc

SPEC = StyleSpec(
    id="pcb-hardware",
    num=6,
    name="Hardware PCB / Silicon Die",
    tagline="Matte solder-mask circuit board, central QFP microchip, gold via pads & animated copper traces",
    description="Unmistakable systems-engineer flex. Renders your profile as a custom printed circuit board with 4 corner mounting holes, a central RK-2026 silicon IC package, gold trace signal pulses routing to 4 peripheral banks, and daughterboard project modules.",
    vibe_tags=["Printed Circuit Board", "Gold Copper Traces", "Systems Engineer Flex", "IC Modules"],
    swatch=["#0c1b18", "#e8ba54", "#34d399"],
    hero_width=800,
    link_height=38,
    card_width=394,
    has_stack=True,
    stack_width=800,
)

THEMES = {
    "dark": {
        "bg": "#081210",
        "board": "#0c1b18",
        "chip": "#122722",
        "chip_hi": "#18332d",
        "border": "#224a40",
        "trace": "#1d4e42",
        "gold": "#e8ba54",
        "copper": "#f59e0b",
        "led": "#34d399",
        "cyan": "#2dd4bf",
        "silk": "#e8f4f0",
        "silk_soft": "#b6d2ca",
        "muted": "#7aa297",
        "hole": "#050b0a",
    },
    "light": {
        "bg": "#f4f9f7",
        "board": "#eaf3ef",
        "chip": "#ffffff",
        "chip_hi": "#f3f8f6",
        "border": "#7fa89b",
        "trace": "#9bc2b6",
        "gold": "#8c3f08",
        "copper": "#9a3412",
        "led": "#046347",
        "cyan": "#0a5c55",
        "silk": "#112520",
        "silk_soft": "#24423b",
        "muted": "#45635b",
        "hole": "#dce7e2",
    },
}


def _mount_hole(cx: float, cy: float, t: dict) -> str:
    return (
        f'<circle cx="{cx}" cy="{cy}" r="8" fill="none" stroke="{t["gold"]}" stroke-width="2" />'
        f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="{t["hole"]}" stroke="{t["border"]}" stroke-width="0.9" />'
    )


def build_hero(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 354

    # 6 metallic gold IC pins on left & right of central chip (x=242..558, y=72..242)
    pins_left = "".join(
        f'<rect x="228" y="{94 + i * 24}" width="14" height="8" rx="1.5" fill="{t["gold"]}" />'
        for i in range(6)
    )
    pins_right = "".join(
        f'<rect x="558" y="{94 + i * 24}" width="14" height="8" rx="1.5" fill="{t["gold"]}" />'
        for i in range(6)
    )
    # Bottom edge gold fingers (cosmetic PCI/edge connector along bottom)
    fingers = "".join(
        f'<rect x="{266 + i * 16}" y="{h - 14}" width="9" height="14" rx="1" fill="{t["gold"]}" opacity="0.72" />'
        for i in range(17)
    )

    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rakesh Kumar — Hardware PCB Silicon Die Profile">
  <style>
    .mono {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
    @keyframes sigA {{
      from {{ stroke-dashoffset: 60; }}
      to   {{ stroke-dashoffset: 0; }}
    }}
    @keyframes sigB {{
      from {{ stroke-dashoffset: 0; }}
      to   {{ stroke-dashoffset: 60; }}
    }}
    @keyframes blinkLed {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.3; }}
    }}
    .tr-a {{ stroke-dasharray: 8 22; animation: sigA 2.2s linear infinite; }}
    .tr-b {{ stroke-dasharray: 7 23; animation: sigB 2.7s linear infinite; }}
    .led  {{ animation: blinkLed 2.1s ease-in-out infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .tr-a, .tr-b, .led {{ animation: none !important; }}
    }}
  </style>

  <defs>
    <clipPath id="pcb-clip"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" /></clipPath>
    <pattern id="pcb-dots" width="18" height="18" patternUnits="userSpaceOnUse">
      <circle cx="9" cy="9" r="0.8" fill="{t["trace"]}" opacity="0.55" />
    </pattern>
  </defs>

  <g clip-path="url(#pcb-clip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["board"]}" />
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#pcb-dots)" />

    <!-- Silkscreen inner board outline -->
    <rect x="12" y="12" width="{w - 24}" height="{h - 24}" rx="8" fill="none" stroke="{t["border"]}" stroke-width="1.1" stroke-dasharray="6 3" opacity="0.7" />

    <!-- 4 realistic corner mounting holes -->
    {_mount_hole(28, 28, t)}
    {_mount_hole(w - 28, 28, t)}
    {_mount_hole(28, h - 28, t)}
    {_mount_hole(w - 28, h - 28, t)}

    <!-- Top silkscreen board identification -->
    <text x="52" y="32" class="mono" font-size="10.2" font-weight="700" fill="{t["gold"]}" letter-spacing="1.1">PCB REV 2.6 // RK-SYS-132457</text>
    <circle cx="670" cy="28" r="3.8" fill="{t["led"]}" class="led" />
    <text x="681" y="32" class="mono" font-size="10.2" font-weight="700" fill="{t["led"]}">PWR OK</text>
    <text x="{w - 52}" y="32" text-anchor="end" class="mono" font-size="10" fill="{t["muted"]}">GND</text>

    <!-- 45-degree chamfered PCB copper traces: Center IC <-> 4 Peripheral Banks -->
    <!-- Top-left bank traces -->
    <path d="M 228 98 L 204 98 L 194 88 L 182 88" stroke="{t["trace"]}" stroke-width="2" fill="none" />
    <path d="M 228 122 L 198 122 L 188 112 L 182 112" stroke="{t["trace"]}" stroke-width="2" fill="none" />
    <path d="M 228 98 L 204 98 L 194 88 L 182 88" stroke="{t["gold"]}" stroke-width="2" fill="none" class="tr-a" />

    <!-- Bottom-left bank traces -->
    <path d="M 228 194 L 204 194 L 194 204 L 182 204" stroke="{t["trace"]}" stroke-width="2" fill="none" />
    <path d="M 228 218 L 198 218 L 188 228 L 182 228" stroke="{t["trace"]}" stroke-width="2" fill="none" />
    <path d="M 228 218 L 198 218 L 188 228 L 182 228" stroke="{t["led"]}" stroke-width="2" fill="none" class="tr-b" />

    <!-- Top-right bank traces -->
    <path d="M 572 98 L 596 98 L 606 88 L 618 88" stroke="{t["trace"]}" stroke-width="2" fill="none" />
    <path d="M 572 122 L 602 122 L 612 112 L 618 112" stroke="{t["trace"]}" stroke-width="2" fill="none" />
    <path d="M 572 98 L 596 98 L 606 88 L 618 88" stroke="{t["led"]}" stroke-width="2" fill="none" class="tr-a" />

    <!-- Bottom-right bank traces -->
    <path d="M 572 194 L 596 194 L 606 204 L 618 204" stroke="{t["trace"]}" stroke-width="2" fill="none" />
    <path d="M 572 218 L 602 218 L 612 228 L 618 228" stroke="{t["trace"]}" stroke-width="2" fill="none" />
    <path d="M 572 218 L 602 218 L 612 228 L 618 228" stroke="{t["gold"]}" stroke-width="2" fill="none" class="tr-b" />

    <!-- Gold via pads at trace junctions -->
    <circle cx="182" cy="88" r="3" fill="{t["gold"]}" />
    <circle cx="182" cy="228" r="3" fill="{t["gold"]}" />
    <circle cx="618" cy="88" r="3" fill="{t["gold"]}" />
    <circle cx="618" cy="228" r="3" fill="{t["gold"]}" />

    <!-- Peripheral Bank U1 (Top-Left) -->
    <rect x="22" y="66" width="160" height="72" rx="5" fill="{t["chip"]}" stroke="{t["border"]}" stroke-width="1.2" />
    <text x="32" y="84" class="mono" font-size="9.4" font-weight="700" fill="{t["gold"]}">U1 // LANGUAGES</text>
    <text x="32" y="104" class="mono" font-size="10.3" font-weight="700" fill="{t["silk"]}">Go · TS · JS · C</text>
    <text x="32" y="122" class="mono" font-size="9.4" fill="{t["muted"]}">C++ · Rust · Py · SQL</text>

    <!-- Peripheral Bank U2 (Bottom-Left) -->
    <rect x="22" y="176" width="160" height="72" rx="5" fill="{t["chip"]}" stroke="{t["border"]}" stroke-width="1.2" />
    <text x="32" y="194" class="mono" font-size="9.4" font-weight="700" fill="{t["led"]}">U2 // API &amp; WEB</text>
    <text x="32" y="214" class="mono" font-size="10.3" font-weight="700" fill="{t["silk"]}">Node · Nest · GQL</text>
    <text x="32" y="232" class="mono" font-size="9.4" fill="{t["muted"]}">React · Next · Vite</text>

    <!-- Peripheral Bank U3 (Top-Right) -->
    <rect x="618" y="66" width="160" height="72" rx="5" fill="{t["chip"]}" stroke="{t["border"]}" stroke-width="1.2" />
    <text x="628" y="84" class="mono" font-size="9.4" font-weight="700" fill="{t["led"]}">U3 // DATA BUS</text>
    <text x="628" y="104" class="mono" font-size="10.3" font-weight="700" fill="{t["silk"]}">Postgres · MySQL</text>
    <text x="628" y="122" class="mono" font-size="9.4" fill="{t["muted"]}">Mongo · SQLite · Redis</text>

    <!-- Peripheral Bank U4 (Bottom-Right) -->
    <rect x="618" y="176" width="160" height="72" rx="5" fill="{t["chip"]}" stroke="{t["border"]}" stroke-width="1.2" />
    <text x="628" y="194" class="mono" font-size="9.4" font-weight="700" fill="{t["gold"]}">U4 // INFRA IO</text>
    <text x="628" y="214" class="mono" font-size="10.3" font-weight="700" fill="{t["silk"]}">GCP · AWS · Docker</text>
    <text x="628" y="232" class="mono" font-size="9.4" fill="{t["muted"]}">Linux · Nvim · tmux</text>

    <!-- Central Silicon QFP Microchip Die -->
    {pins_left}
    {pins_right}
    <rect x="242" y="64" width="316" height="186" rx="8" fill="{t["chip"]}" stroke="{t["gold"]}" stroke-width="1.6" />
    <rect x="249" y="71" width="302" height="172" rx="5" fill="none" stroke="{t["border"]}" stroke-width="1" />
    <!-- Pin-1 orientation notch dot -->
    <circle cx="264" cy="86" r="4.5" fill="{t["gold"]}" />
    <text x="538" y="89" text-anchor="end" class="mono" font-size="9.5" font-weight="700" fill="{t["muted"]}">MCU-2026</text>

    <text x="400" y="128" text-anchor="middle" class="mono" font-size="26" font-weight="800" fill="{t["silk"]}" letter-spacing="1.1">RAKESH KUMAR</text>
    <text x="400" y="153" text-anchor="middle" class="sans" font-size="12.4" font-weight="700" fill="{t["gold"]}">Full-Stack &amp; Backend Systems Engineer</text>

    <line x1="274" y1="170" x2="526" y2="170" stroke="{t["border"]}" stroke-width="1" />

    <text x="400" y="194" text-anchor="middle" class="mono" font-size="11.2" fill="{t["silk_soft"]}">APIs · Event Pipelines · Local CLIs</text>
    <text x="400" y="216" text-anchor="middle" class="mono" font-size="10.5" fill="{t["led"]}">SHIPPING: clipforge (Go + FFmpeg)</text>

    <!-- Bottom board status bus + gold edge fingers -->
    <text x="52" y="294" class="mono" font-size="10.4" fill="{t["silk_soft"]}">WORKSTATION: <tspan fill="{t["gold"]}" font-weight="700">Neovim 0.12 · tmux · Zsh · GNU Stow</tspan></text>
    <text x="{w - 52}" y="294" text-anchor="end" class="mono" font-size="10.2" fill="{t["muted"]}">@RakeshKumar132457</text>

    {fingers}
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="none" stroke="{t["border"]}" stroke-width="1.3" />
</svg>
'''


def build_link(mode: str, key: str) -> str:
    t = THEMES[mode]
    meta = {
        "resume": ("P1", "RESUME.PDF", t["gold"], 154),
        "linkedin": ("P2", "LINKEDIN", t["led"], 140),
        "email": ("P3", "EMAIL", t["cyan"], 118),
    }
    pin, label, accent, w = meta[key]
    h = 38
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(label)}">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" fill="{t["board"]}" stroke="{t["border"]}" stroke-width="1.2" />
  <!-- Gold via pad -->
  <circle cx="18" cy="19" r="6" fill="none" stroke="{accent}" stroke-width="2" />
  <circle cx="18" cy="19" r="2.2" fill="{t["hole"]}" />
  <text x="32" y="23" font-family="{MONO}" font-size="10" font-weight="700" fill="{accent}">{pin}</text>
  <text x="52" y="23" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t["silk"]}">{label}</text>
  <text x="{w - 12}" y="23" text-anchor="end" font-family="{MONO}" font-size="11" fill="{t["muted"]}">↗</text>
</svg>
'''


def build_card(mode: str, idx: int) -> str:
    t = THEMES[mode]
    p = PROJECTS[idx]
    accents = [t["led"], t["gold"], t["cyan"], t["copper"]]
    accent = accents[idx]
    w, h = 394, 136
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(p["name"])}: {esc(p["line1"])} {esc(p["line2"])}">
  <defs>
    <clipPath id="pcbc-{idx}"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" /></clipPath>
  </defs>
  <g clip-path="url(#pcbc-{idx})">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["board"]}" />
    <rect x="0" y="0" width="{w}" height="32" fill="{t["chip"]}" />
    <line x1="0" y1="32.5" x2="{w}" y2="32.5" stroke="{t["border"]}" stroke-width="1" />

    <!-- Corner gold via -->
    <circle cx="17" cy="16" r="4.5" fill="none" stroke="{t["gold"]}" stroke-width="1.6" />
    <circle cx="17" cy="16" r="1.6" fill="{t["hole"]}" />

    <text x="30" y="20" font-family="{MONO}" font-size="10" font-weight="700" fill="{accent}">MOD-0{idx + 1}</text>
    <text x="80" y="20.5" font-family="{MONO}" font-size="13" font-weight="800" fill="{t["silk"]}">{esc(p["name"])}</text>
    <circle cx="{w - 18}" cy="16" r="3.5" fill="{accent}" />

    <text x="16" y="59" font-family="{SANS}" font-size="12.3" fill="{t["silk_soft"]}">{esc(p["line1"])}</text>
    <text x="16" y="78" font-family="{SANS}" font-size="12.3" fill="{t["muted"]}">{esc(p["line2"])}</text>

    <line x1="16" y1="100" x2="{w - 16}" y2="100" stroke="{t["trace"]}" stroke-width="1.2" />
    <circle cx="19" cy="100" r="2.2" fill="{t["gold"]}" />
    <circle cx="{w - 19}" cy="100" r="2.2" fill="{t["gold"]}" />

    <text x="16" y="121" font-family="{MONO}" font-size="10.6" fill="{t["gold"]}">{esc(p["stack"])}</text>
    <text x="{w - 16}" y="121" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="700" fill="{accent}">BUS ↗</text>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" fill="none" stroke="{t["border"]}" stroke-width="1.2" />
</svg>
'''


def build_stack(mode: str) -> str:
    t = THEMES[mode]
    w, h = 800, 122
    col_w = 192
    accents = [t["gold"], t["led"], t["cyan"], t["copper"]]
    banks = ["BANK A", "BANK B", "BANK C", "BANK D"]
    cols = []
    for i, g in enumerate(STACK_4COL):
        x0 = 18 + i * col_w
        if i > 0:
            cols.append(f'<line x1="{x0 - 9}" y1="34" x2="{x0 - 9}" y2="{h - 12}" stroke="{t["trace"]}" stroke-width="1" />')
        cols.append(f'<text x="{x0}" y="51" font-family="{MONO}" font-size="9.8" font-weight="700" fill="{accents[i]}">{banks[i]} · {esc(g["code"])}</text>')
        for j, line in enumerate(g["lines"]):
            cols.append(f'<text x="{x0}" y="{71 + j * 17}" font-family="{SANS}" font-size="11.3" fill="{t["silk_soft"]}">{esc(line)}</text>')

    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Hardware PCB Pinout Technical Stack">
  <defs>
    <clipPath id="pcb-st"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" /></clipPath>
  </defs>
  <g clip-path="url(#pcb-st)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t["board"]}" />
    <rect x="0" y="0" width="{w}" height="28" fill="{t["chip"]}" />
    <line x1="0" y1="28.5" x2="{w}" y2="28.5" stroke="{t["border"]}" stroke-width="1" />
    <text x="18" y="18" font-family="{MONO}" font-size="10.2" font-weight="700" fill="{t["gold"]}">SILKSCREEN PINOUT // FULL TECHNICAL MATRIX</text>
    <text x="{w - 18}" y="18" text-anchor="end" font-family="{MONO}" font-size="9.8" fill="{t["led"]}">4 BANKS ONLINE</text>
    {"".join(cols)}
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" fill="none" stroke="{t["border"]}" stroke-width="1.2" />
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
