#!/usr/bin/env python3
"""Render the language-split card for the profile README.

Aggregates code across all public, non-fork repositories and writes two
theme-matched SVGs:

    assets/langs-dark.svg
    assets/langs-light.svg

Method (deliberately different from a raw byte count): languages are
detected from file extensions in each repository tree, and every repository
counts as exactly one vote, split between its languages by size. One
2.9 MB bundled bot.js would otherwise swallow the whole card, and a single
HTML file with inlined images would look like "98% HTML". Per-repository
normalisation keeps the split honest: it reads as "in what share of my
projects does each language carry the code".

Standard library only:

    GITHUB_TOKEN=... python3 scripts/gen_langs.py
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

LOGIN = os.environ.get("PROFILE_LOGIN", "egor-ppetrov")
API = "https://api.github.com"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from theme import MONO, SANS, THEMES  # noqa: E402

W, H = 1000, 222
TOP_N = 6

EXT_LANG = {
    ".py": "Python", ".js": "JavaScript", ".mjs": "JavaScript", ".cjs": "JavaScript",
    ".html": "HTML", ".css": "CSS", ".php": "PHP", ".ts": "TypeScript",
    ".tsx": "TypeScript", ".jsx": "JavaScript", ".rb": "Ruby", ".rs": "Rust",
    ".go": "Go", ".java": "Java", ".c": "C", ".h": "C", ".cpp": "C++",
    ".cc": "C++", ".sh": "Shell",  # note: no ".sql" — *.sql here is a binary SQLite dump, not code
}
SKIP_DIRS = ("node_modules/", ".git/", "vendor/", "dist/", "build/")

PALETTE = {
    "Python": "#4B8BBE",
    "JavaScript": "#D9A62E",
    "HTML": "#D96C47",
    "CSS": "#6C8CD5",
    "PHP": "#8B7BD8",
    "TypeScript": "#5B9BD5",
    "Rust": "#C46A4A",
    "Ruby": "#C94F5E",
    "Go": "#3FA9B8",
    "Java": "#C96A3A",
    "C": "#7A9BA8",
    "C++": "#8B7BC7",
    "Shell": "#4CAF7D",
    "SQL": "#5E9EA6",
    "Other": "#7A9282",
}


def api_get(path: str, token: str) -> dict | list:
    req = urllib.request.Request(
        f"{API}{path}",
        headers={
            "Authorization": f"bearer {token}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "profile-langs-card",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as exc:  # pragma: no cover - network only
        sys.exit(f"GitHub API error {exc.code} on {path}: {exc.read().decode()[:300]}")


def collect(token: str) -> dict:
    repos = api_get(f"/users/{LOGIN}/repos?per_page=100&type=owner", token)
    votes: dict[str, float] = {}
    used = 0
    for repo in repos:  # type: ignore[union-attr]
        if repo.get("fork"):
            continue
        branch = repo.get("default_branch") or "main"
        tree = api_get(f"/repos/{LOGIN}/{repo['name']}/git/trees/{branch}?recursive=1", token)
        per_lang: dict[str, int] = {}
        for entry in tree.get("tree", []):  # type: ignore[union-attr]
            if entry.get("type") != "blob":
                continue
            path = entry.get("path", "")
            if path.startswith(SKIP_DIRS) or "/node_modules/" in path:
                continue
            suffix = "." + path.rsplit(".", 1)[-1].lower() if "." in path.rsplit("/", 1)[-1] else ""
            lang = EXT_LANG.get(suffix)
            if lang:
                per_lang[lang] = per_lang.get(lang, 0) + (entry.get("size") or 0)
        total = sum(per_lang.values())
        if not total:
            continue
        used += 1
        for lang, size in per_lang.items():
            votes[lang] = votes.get(lang, 0.0) + size / total

    ranked = sorted(votes.items(), key=lambda kv: -kv[1])
    top = [(name, value) for name, value in ranked[:TOP_N]]
    rest = sum(v for _, v in ranked[TOP_N:])
    if rest > 0.001:
        top.append(("Other", rest))
    return {"languages": top, "repos": used, "generated": __import__("datetime").date.today().isoformat()}


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def card(theme: str, stats: dict) -> str:
    t = THEMES[theme]
    langs = stats["languages"]
    total = sum(v for _, v in langs) or 1.0

    x0, x1 = 64, W - 64
    bar_y, bar_h = 104, 20
    bar_w = x1 - x0
    segments, legend = [], []
    cx = float(x0)
    for i, (name, value) in enumerate(langs):
        share = value / total
        w = bar_w * share
        color = PALETTE.get(name, "#7A9282")
        # Round only the outer corners of the whole bar.
        rx_l = 10 if i == 0 else 2
        rx_r = 10 if i == len(langs) - 1 else 2
        segments.append(
            f'      <rect x="{cx:.1f}" y="{bar_y}" width="{max(w - 2, 6):.1f}" height="{bar_h}" rx="{min(rx_l, rx_r)}" fill="{color}"/>'
        )
        if w > 64:
            pct = f"{share * 100:.0f}%"
            segments.append(
                f'      <text x="{cx + w / 2:.1f}" y="{bar_y + 14.5}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="600" fill="#0B100D">{esc(pct)}</text>'
            )
        cx += w

    # Legend: two rows of chips.
    lx, ly = 64, 158
    for name, value in langs:
        share = value / total
        color = PALETTE.get(name, "#7A9282")
        label = f"{name} · {share * 100:.0f}%"
        w = 28 + len(label) * 7.4
        if lx + w > x1 and lx > 64:
            lx, ly = 64, ly + 30
        legend.append(
            f'      <g><circle cx="{lx + 6}" cy="{ly - 4}" r="5" fill="{color}"/>'
            f'<text x="{lx + 18}" y="{ly}" font-family="{MONO}" font-size="12.5" fill="{t["text_soft"]}">{esc(label)}</text></g>'
        )
        lx += w + 18

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
  <title id="t">Языки по репозиториям</title>
  <desc id="d">Каждый публичный репозиторий — один голос, разделённый между его языками по размеру файлов.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['bg0']}"/><stop offset="1" stop-color="{t['bg1']}"/>
    </linearGradient>
    <pattern id="dots" width="21" height="21" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1.05" fill="{t['dot']}" fill-opacity="{t['dot_op']}"/>
    </pattern>
    <clipPath id="frame"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18"/></clipPath>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>

    <text x="64" y="52" font-family="{MONO}" font-size="11" letter-spacing="3.2" fill="{t['eyebrow']}">STACK</text>
    <text x="64" y="80" font-family="{SANS}" font-size="21" font-weight="700" letter-spacing="-0.4" fill="{t['text']}">Языки по репозиториям</text>
    <text x="{W - 64}" y="74" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="1.6" fill="{t['muted']}">{stats['repos']} РЕПОЗИТОРИЯ</text>

{chr(10).join(segments)}
{chr(10).join(legend)}
    <text x="64" y="{H - 14}" font-family="{MONO}" font-size="10" fill="{t['label']}">каждый репозиторий = 1 голос · по расширениям файлов · обновлено {stats['generated']}</text>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
</svg>"""


def main() -> None:
    token = os.environ.get("GITHUB_TOKEN", "")
    if not token:
        sys.exit("GITHUB_TOKEN is required (workflow passes secrets.GITHUB_TOKEN; locally: gh auth token)")
    stats = collect(token)
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        (OUT / f"langs-{theme}.svg").write_text(card(theme, stats), encoding="utf-8")
        print(f"wrote assets/langs-{theme}.svg (repos={stats['repos']}, langs={stats['languages']})")


if __name__ == "__main__":
    main()
