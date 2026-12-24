#!/usr/bin/env python3
"""Shared palette and font stacks for the profile cards.

The palette is taken from Egors portfolio site (egor-ppetrov.github.io):
near-black green-tinted background, phosphor green accent (#00FF41),
JetBrains Mono for terminal text, Inter for headings. The light theme
keeps the same hue family, just darkened (#008F2B) so text stays readable
on white. All three generators (banner, commits, languages) draw with the
same colours, so the cards look like one set.
"""

from __future__ import annotations

SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

THEMES = {
    "dark": dict(
        bg0="#050706", bg1="#0A0F0C", border="#1E3327",
        dot="#00FF41", dot_op="0.055",
        green="#00FF41", green_bright="#67FF8E", green_dim="#008F2B",
        text="#F3FFF6", text_soft="#C9DCCF", muted="#92A99A", label="#5F7666",
        name_from="#FFFFFF", name_to="#B9D8C2",
        eyebrow="#00FF41", tagline="#A9BFAE",
        pill_bg="#0B120E", pill_border="#24402F", pill_text="#C9DCCF",
        term_bg="#070B08", term_border="#24402F",
        term_text="#D7E8DB", term_muted="#7A9282",
        term_green="#00FF41", term_bright="#67FF8E",
        bar="#223A2B", bar_accent="#00FF41", stub="#16241B",
        hair="#1C2B21",
        shadow="#000000", shadow_op="0.45",
    ),
    "light": dict(
        bg0="#FFFFFF", bg1="#EFFAF2", border="#CFE8D6",
        dot="#008F2B", dot_op="0.07",
        green="#008F2B", green_bright="#00A63A", green_dim="#008F2B",
        text="#0B1F12", text_soft="#2E4436", muted="#5C7263", label="#82917F",
        name_from="#06210F", name_to="#14532D",
        eyebrow="#008F2B", tagline="#51685A",
        pill_bg="#FFFFFF", pill_border="#CFE8D6", pill_text="#2E4436",
        # The terminal stays dark in both themes: it is a window, not a panel.
        term_bg="#070B08", term_border="#BFDCC8",
        term_text="#D7E8DB", term_muted="#7A9282",
        term_green="#00FF41", term_bright="#67FF8E",
        bar="#BEDEC9", bar_accent="#008F2B", stub="#E3F2E7",
        hair="#E1EFE5",
        shadow="#9DB8A6", shadow_op="0.25",
    ),
}
