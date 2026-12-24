#!/usr/bin/env python3
"""Generate the profile banner (light + dark) as static SVG.

    python3 scripts/gen_banner.py

Writes assets/banner-dark.svg and assets/banner-light.svg.

Geometry is tuned for GitHub's ~880px content column: the banner is 1000px
wide, so it scales almost 1:1 and the 12.5px terminal type stays legible.
The right-hand terminal mirrors the hero window on the portfolio site.
"""

from __future__ import annotations

from pathlib import Path

W, H = 1000, 340

import os
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from theme import MONO, SANS, THEMES  # noqa: E402

PX = 56                       # left column x
TX, TY, TW, TH = 568, 56, 376, 228   # terminal window
EYEBROW_Y = 86
NAME_Y, TAG_Y, SUB_Y = 144, 184, 210
AWARD_Y = 226
PILL_Y = 288


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def pill(x: float, y: float, text: str, t: dict) -> tuple[str, float]:
    pad, dot_w, size = 13, 12, 12.0
    w = pad * 2 + dot_w + len(text) * size * 0.62
    h = 28
    svg = f"""    <g>
      <rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1"/>
      <circle cx="{x + pad:.1f}" cy="{y + h / 2}" r="3" fill="{t['term_green']}"/>
      <text x="{x + pad + dot_w + (w - pad * 2 - dot_w) / 2:.1f}" y="{y + h / 2 + 4.1}" text-anchor="middle" font-family="{MONO}" font-size="{size}" fill="{t['pill_text']}">{esc(text)}</text>
    </g>"""
    return svg, w


def tag(x: float, y: float, text: str, t: dict) -> tuple[str, float]:
    size = 10.5
    w = 16 + len(text) * size * 0.62
    h = 22
    svg = f"""<g><rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="5" fill="none" stroke="{t['pill_border']}" stroke-width="1"/><text x="{x + w / 2:.1f}" y="{y + h / 2 + 3.8:.1f}" text-anchor="middle" font-family="{MONO}" font-size="{size}" fill="{t['term_bright']}">{esc(text)}</text></g>"""
    return svg, w


def banner(name: str) -> str:
    t = THEMES[name]
    x = PX
    pills = []
    # Same four public projects as the README, in the same order.
    for label in ("portfolio", "coreline_game_bot", "training", "vr_165_bot"):
        svg, w = pill(x, PILL_Y, label, t)
        pills.append(svg)
        x += w + 9

    # Capability tags inside the terminal.
    tx = TX + 24
    tags = []
    for label in ("WEB", "CRM", "BOTS", "MINI APPS"):
        svg, w = tag(tx, TY + 176, label, t)
        tags.append(svg)
        tx += w + 7

    def line(dy: int, inner: str) -> str:
        return (
            f'      <text x="{TX + 24}" y="{TY + dy}" font-family="{MONO}" font-size="12.5" '
            f'xml:space="preserve" direction="ltr">{inner}</text>'
        )

    p, g, m, b = t["term_bright"], t["term_green"], t["term_muted"], t["term_text"]
    term_lines = "\n".join([
        line(66,  f'<tspan fill="{p}">$</tspan> <tspan fill="{b}">profile.get()</tspan>'),
        line(88,  f'<tspan fill="{m}">  name:</tspan> <tspan fill="{g}">"Egor Petrov"</tspan>'),
        line(110, f'<tspan fill="{m}">  role:</tspan> <tspan fill="{g}">"web &amp; product developer"</tspan>'),
        line(132, f'<tspan fill="{m}">  focus:</tspan> <tspan fill="{g}">"web products &amp; automation"</tspan>'),
        line(160, f'<tspan fill="{p}">$</tspan> <tspan fill="{b}">capabilities.list()</tspan>'),
        line(218, f'<tspan fill="{p}">$</tspan> <tspan fill="{b}">system.status</tspan>'),
        line(240, f'<tspan fill="{g}">ONLINE · READY_TO_BUILD</tspan> <tspan fill="{b}">&#9646;</tspan>'),
    ])

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
  <title id="t">Egor Petrov — web &amp; product developer</title>
  <desc id="d">Profile banner: landing pages, CRM systems, Telegram bots and mini apps. On the right — a terminal with the profile and an ONLINE status.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['bg0']}"/><stop offset="1" stop-color="{t['bg1']}"/>
    </linearGradient>
    <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['name_from']}"/><stop offset="1" stop-color="{t['name_to']}"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{t['green']}" stop-opacity="0.14"/><stop offset="1" stop-color="{t['green']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dots" width="21" height="21" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1.05" fill="{t['dot']}" fill-opacity="{t['dot_op']}"/>
    </pattern>
    <clipPath id="frame"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22"/></clipPath>
    <filter id="lift" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="9" stdDeviation="13" flood-color="{t['shadow']}" flood-opacity="{t['shadow_op']}"/>
    </filter>
    <style>
      .caret {{ animation: blink 1.15s steps(1, end) infinite; }}
      .pulse {{ animation: pulse 3.6s ease-in-out infinite; }}
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes pulse {{ 0%, 100% {{ opacity: 0.35; }} 50% {{ opacity: 0.9; }} }}
      @media (prefers-reduced-motion: reduce) {{ .caret, .pulse {{ animation: none; }} }}
    </style>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <ellipse cx="120" cy="-20" rx="400" ry="270" fill="url(#glow)"/>
    <ellipse cx="940" cy="{H + 20}" rx="360" ry="240" fill="url(#glow)"/>
    <rect width="{W}" height="2.4" fill="{t['green']}" opacity="0.85"/>

    <circle class="pulse" cx="{PX + 3}" cy="{EYEBROW_Y - 4}" r="4.2" fill="{t['green']}"/>
    <text x="{PX + 17}" y="{EYEBROW_Y}" font-family="{MONO}" font-size="11" letter-spacing="3.4" fill="{t['eyebrow']}">HELLO, I&#8217;M</text>

    <text x="{PX - 2}" y="{NAME_Y}" font-family="{SANS}" font-size="56" font-weight="750" letter-spacing="-1.3" fill="url(#name)">Egor Petrov</text>
    <text x="{PX}" y="{TAG_Y}" font-family="{SANS}" font-size="19" fill="{t['tagline']}">Web &amp; product developer</text>
    <text x="{PX}" y="{SUB_Y}" font-family="{SANS}" font-size="13.5" fill="{t['muted']}">Landing pages · CRM systems · Telegram bots · mini apps</text>

    <g>
      <rect x="{PX}" y="{AWARD_Y}" width="248" height="30" rx="8" fill="none" stroke="{t['pill_border']}" stroke-width="1"/>
      <text x="{PX + 14}" y="{AWARD_Y + 20}" font-family="{MONO}" font-size="11.5" letter-spacing="1.2" fill="{t['eyebrow']}">◆ ITMO / WINNER / 2026</text>
    </g>

{chr(10).join(pills)}

    <g filter="url(#lift)">
      <rect x="{TX}" y="{TY}" width="{TW}" height="{TH}" rx="14" fill="{t['term_bg']}" stroke="{t['term_border']}" stroke-width="1"/>
      <circle cx="{TX + 20}" cy="{TY + 18}" r="4" fill="#3A4A3F"/>
      <circle cx="{TX + 36}" cy="{TY + 18}" r="4" fill="#3A4A3F"/>
      <circle cx="{TX + 52}" cy="{TY + 18}" r="4" fill="{t['green_dim']}"/>
      <text x="{TX + TW / 2:.0f}" y="{TY + 22}" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="0.8" fill="{t['term_muted']}">egor.petrov · ~/portfolio/profile</text>
      <text x="{TX + TW - 16}" y="{TY + 22}" text-anchor="end" font-family="{MONO}" font-size="9" letter-spacing="1.4" fill="{t['green_dim']}">SECURE</text>
      <line x1="{TX + 14}" y1="{TY + 36}" x2="{TX + TW - 14}" y2="{TY + 36}" stroke="{t['term_border']}" stroke-width="1" opacity="0.6"/>
{term_lines}
      {''.join(tags)}
    </g>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
</svg>"""


def main() -> None:
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        (out / f"banner-{theme}.svg").write_text(banner(theme), encoding="utf-8")
        print(f"wrote assets/banner-{theme}.svg")


if __name__ == "__main__":
    main()
