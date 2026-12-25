#!/usr/bin/env python3
"""Shared profile data, SVG helpers, and GitHub-compatible README markup builders."""

from __future__ import annotations

import html
from dataclasses import dataclass

MONO = "'JetBrains Mono', 'Fira Code', 'SFMono-Regular', ui-monospace, Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Iowan Old Style', 'Palatino Linotype', 'Times New Roman', serif"

PROFILE = {
    "name": "Rakesh Kumar",
    "handle": "RakeshKumar132457",
    "role": "Full-Stack & Backend Systems Engineer",
    "email": "rakesh.kumar.132457@gmail.com",
    "mailto": "mailto:rakesh.kumar.132457@gmail.com",
    "linkedin": "https://www.linkedin.com/in/rakeshkumar1324",
    "resume": "https://github.com/RakeshKumar132457/resume/blob/main/Rakesh_Kumar_Resume.pdf",
}

PROJECTS = [
    {
        "key": "clipforge",
        "name": "clipforge",
        "url": "https://github.com/RakeshKumar132457/clipforge",
        "tag": "CLI · STUDIO",
        "short_tag": "VIDEO CLI",
        "line1": "Single-binary Go video CLI for trimming, merging,",
        "line2": "compression presets, 2-pass GIFs & local studio.",
        "compact1": "Single-binary Go + FFmpeg video CLI:",
        "compact2": "trim, merge, compress, GIFs & studio.",
        "stack": "Go · FFmpeg · SQLite · Docker",
    },
    {
        "key": "dotfiles",
        "name": "dotfiles",
        "url": "https://github.com/RakeshKumar132457/dotfiles",
        "tag": "LINUX ENV",
        "short_tag": "WORKSTATION",
        "line1": "Distro-independent Neovim 0.12+, tmux, Zsh,",
        "line2": "Zellij, Starship, Kitty/WezTerm & clangd via Stow.",
        "compact1": "Distro-independent Neovim 0.12+, tmux,",
        "compact2": "Zsh, Zellij, clangd & GNU Stow setup.",
        "stack": "Neovim · tmux · Zsh · GNU Stow",
    },
    {
        "key": "goapp",
        "name": "go-app",
        "url": "https://github.com/RakeshKumar132457/go-app",
        "tag": "API TEMPLATE",
        "short_tag": "GO REST",
        "line1": "Layered Go REST API starter with clean handlers,",
        "line2": "services, middleware chains & Postgres migrations.",
        "compact1": "Layered Go REST starter: handlers,",
        "compact2": "services, middleware & PG migrations.",
        "stack": "Go · PostgreSQL · REST",
    },
    {
        "key": "quizdrive",
        "name": "quiz-drive",
        "url": "https://github.com/RakeshKumar132457/quiz-drive",
        "tag": "WEB APP",
        "short_tag": "TYPESCRIPT",
        "line1": "Modular TypeScript car-racing quiz & reporting",
        "line2": "app with Chart.js breakdowns & CSV export.",
        "compact1": "TypeScript car-racing quiz & analytics",
        "compact2": "app with Chart.js charts & CSV export.",
        "stack": "TypeScript · Vite · Chart.js",
    },
]

LINKS = [
    {
        "key": "resume",
        "label": "Resume",
        "url": PROFILE["resume"],
        "alt": "Rakesh Kumar Resume PDF",
    },
    {
        "key": "linkedin",
        "label": "LinkedIn",
        "url": PROFILE["linkedin"],
        "alt": "Rakesh Kumar on LinkedIn",
    },
    {
        "key": "email",
        "label": "Email",
        "url": PROFILE["mailto"],
        "alt": "Email Rakesh Kumar",
    },
]

STACK_4COL = [
    {
        "num": "01",
        "roman": "I.",
        "code": "LANG",
        "title": "Languages",
        "lines": [
            "Go · TypeScript · C/C++",
            "JavaScript · Rust · Python",
            "Java · SQL",
        ],
    },
    {
        "num": "02",
        "roman": "II.",
        "code": "API",
        "title": "Backend & APIs",
        "lines": [
            "Node.js · NestJS",
            "Express · GraphQL",
            "REST · FFmpeg",
        ],
    },
    {
        "num": "03",
        "roman": "III.",
        "code": "WEB",
        "title": "Frontend",
        "lines": [
            "React · Next.js",
            "Angular · Vite",
            "Tailwind CSS",
        ],
    },
    {
        "num": "04",
        "roman": "IV.",
        "code": "INFRA",
        "title": "Data & Cloud",
        "lines": [
            "PostgreSQL · MySQL",
            "MongoDB · SQLite · Redis",
            "GCP · AWS · Docker · Linux",
        ],
    },
]

STACK_2X2 = [
    {
        "code": "LANG",
        "title": "Languages",
        "row1": "Go · TypeScript · JavaScript · C/C++",
        "row2": "Rust · Python · Java · SQL",
    },
    {
        "code": "BACKEND & WEB",
        "title": "Backend & Frontend",
        "row1": "Node.js · NestJS · Express · GraphQL · REST",
        "row2": "React · Next.js · Angular · Tailwind CSS · Vite",
    },
    {
        "code": "DATA STORES",
        "title": "Databases & Cache",
        "row1": "PostgreSQL · MySQL · MongoDB",
        "row2": "SQLite · Redis",
    },
    {
        "code": "CLOUD & CRAFT",
        "title": "Cloud & Workstation",
        "row1": "GCP · AWS · Docker · Linux",
        "row2": "Neovim · tmux · Zsh · GNU Stow",
    },
]


@dataclass
class StyleSpec:
    id: str
    num: int
    name: str
    tagline: str
    description: str
    vibe_tags: list[str]
    swatch: list[str]  # 3 hex accents for preview switcher pill
    hero_width: int
    link_height: int
    card_width: int
    has_stack: bool
    stack_width: int


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def build_readme_markdown(spec: StyleSpec, asset_prefix: str = "./assets") -> str:
    """Return 100% real GitHub-compatible README.md using local <picture> Dark/Light SVGs."""
    lines: list[str] = []
    # Hero
    lines.append(f'''<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="{asset_prefix}/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="{asset_prefix}/hero-light.svg" />
    <img alt="{esc(PROFILE["name"])} — {esc(spec.name)}" src="{asset_prefix}/hero-light.svg" width="{spec.hero_width}" />
  </picture>
</p>''')

    # Action links
    link_blocks = []
    for lk in LINKS:
        k = lk["key"]
        link_blocks.append(f'''  <a href="{esc(lk["url"])}">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="{asset_prefix}/link-{k}-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="{asset_prefix}/link-{k}-light.svg" />
      <img alt="{esc(lk["alt"])}" src="{asset_prefix}/link-{k}-light.svg" height="{spec.link_height}" />
    </picture>
  </a>''')
    lines.append('<p align="center">\n' + "\n  &nbsp;\n".join(link_blocks) + "\n</p>")

    # 2x2 Project Cards
    p0, p1, p2, p3 = PROJECTS

    def proj_block(p: dict) -> str:
        k = p["key"]
        alt = f'{p["name"]} — {p["line1"]} {p["line2"]}'
        return f'''  <a href="{esc(p["url"])}">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="{asset_prefix}/card-{k}-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="{asset_prefix}/card-{k}-light.svg" />
      <img alt="{esc(alt)}" src="{asset_prefix}/card-{k}-light.svg" width="{spec.card_width}" />
    </picture>
  </a>'''

    lines.append(
        '<p align="center">\n'
        + proj_block(p0)
        + "\n  &nbsp;\n"
        + proj_block(p1)
        + "\n  <br />\n"
        + proj_block(p2)
        + "\n  &nbsp;\n"
        + proj_block(p3)
        + "\n</p>"
    )

    # Optional Stack strip
    if spec.has_stack:
        lines.append(f'''<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="{asset_prefix}/stack-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="{asset_prefix}/stack-light.svg" />
    <img alt="{esc(PROFILE["name"])} technical stack and toolchain" src="{asset_prefix}/stack-light.svg" width="{spec.stack_width}" />
  </picture>
</p>''')

    return "\n\n".join(lines) + "\n"
