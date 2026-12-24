#!/usr/bin/env python3
"""Render the commit-activity card for the profile README.

Pulls the last 12 months of contribution data from the GitHub GraphQL API and
writes two theme-matched SVG files:

    assets/commits-dark.svg
    assets/commits-light.svg

Standard library only, so the workflow needs no pip install:

    GITHUB_TOKEN=... python3 scripts/gen_stats.py

The workflow runs it daily; running it by hand is fine too.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

LOGIN = os.environ.get("PROFILE_LOGIN", "egor-ppetrov")
API = "https://api.github.com/graphql"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from theme import MONO, SANS, THEMES  # noqa: E402

W, H = 1000, 250
MONTHS_BACK = 12
MONTHS_RU = ["янв", "фев", "мар", "апр", "май", "июн",
             "июл", "авг", "сен", "окт", "ноя", "дек"]


# ---------------------------------------------------------------- data fetching

def gql(query: str, variables: dict, token: str) -> dict:
    body = json.dumps({"query": query, "variables": variables}).encode()
    req = urllib.request.Request(
        API,
        data=body,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "profile-stats-card",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read())
    except urllib.error.HTTPError as exc:  # pragma: no cover - network only
        sys.exit(f"GitHub API error {exc.code}: {exc.read().decode()[:400]}")
    if "errors" in payload:
        sys.exit(f"GraphQL errors: {payload['errors']}")
    return payload["data"]


YEAR_QUERY = """
query($login:String!, $from:DateTime!, $to:DateTime!) {
  user(login:$login) {
    contributionsCollection(from:$from, to:$to) {
      totalCommitContributions
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def first_month_of_window(today: dt.date, months: int = MONTHS_BACK) -> tuple[int, int]:
    """First month of the trailing window, so totals and bars cover the same span."""
    index = today.year * 12 + (today.month - 1) - (months - 1)
    return index // 12, index % 12 + 1


def collect(token: str, today: dt.date) -> dict:
    fy, fm = first_month_of_window(today)
    start = dt.datetime(fy, fm, 1, tzinfo=dt.timezone.utc)
    end = dt.datetime(today.year, today.month, today.day, 23, 59, 59, tzinfo=dt.timezone.utc)
    data = gql(YEAR_QUERY, {
        "login": LOGIN,
        "from": start.isoformat().replace("+00:00", "Z"),
        "to": end.isoformat().replace("+00:00", "Z"),
    }, token)["user"]["contributionsCollection"]

    per_month: dict[tuple[int, int], int] = {}
    for week in data["contributionCalendar"]["weeks"]:
        for day in week["contributionDays"]:
            d = dt.date.fromisoformat(day["date"])
            per_month[(d.year, d.month)] = per_month.get((d.year, d.month), 0) + day["contributionCount"]

    months: list[tuple[int, int]] = []
    y, m = fy, fm
    for _ in range(MONTHS_BACK):
        months.append((y, m))
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)

    # Total is the sum of the calendar bars, so the headline number always
    # matches the chart (totalCommitContributions can differ slightly).
    total = sum(per_month.get((yy, mm), 0) for yy, mm in months)
    return {
        "total": total,
        "bars": [(yy, mm, per_month.get((yy, mm), 0)) for yy, mm in months],
        "generated": today.isoformat(),
    }


# ---------------------------------------------------------------- rendering

def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def card(theme: str, stats: dict) -> str:
    t = THEMES[theme]
    bars = stats["bars"]
    peak = max(v for _, _, v in bars) or 1
    total = stats["total"]

    x0, x1 = 64, W - 64
    base_y, top_y = 186, 84
    slot = (x1 - x0) / len(bars)
    bar_w = 40
    chart = []
    for i, (y, m, v) in enumerate(bars):
        cx = x0 + slot * i + slot / 2
        h = max(4.0, (base_y - top_y) * v / peak)
        color = t["bar_accent"] if v == peak and v > 0 else t["bar"]
        chart.append(
            f'      <rect x="{cx - bar_w / 2:.1f}" y="{base_y - h:.1f}" width="{bar_w}" height="{h:.1f}" rx="5" fill="{color}"/>'
        )
        chart.append(
            f'      <text x="{cx:.1f}" y="{base_y + 22}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{t["label"]}">{MONTHS_RU[m - 1]}</text>'
        )
        if v > 0:
            chart.append(
                f'      <text x="{cx:.1f}" y="{base_y - h - 9:.1f}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="600" fill="{t["text_soft"]}">{v}</text>'
            )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
  <title id="t">Коммиты за последние 12 месяцев</title>
  <desc id="d">Всего {total} коммитов в публичных репозиториях за последние 12 месяцев, по месяцам.</desc>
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

    <text x="64" y="52" font-family="{MONO}" font-size="11" letter-spacing="3.2" fill="{t['eyebrow']}">ACTIVITY</text>
    <text x="64" y="80" font-family="{SANS}" font-size="21" font-weight="700" letter-spacing="-0.4" fill="{t['text']}">Коммиты по месяцам</text>

    <text x="{W - 64}" y="72" text-anchor="end" font-family="{SANS}" font-size="36" font-weight="750" letter-spacing="-1" fill="{t['text']}">{total}</text>
    <text x="{W - 64}" y="92" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="1.6" fill="{t['muted']}">КОММИТОВ · 12 МЕСЯЦЕВ</text>

    <line x1="64" y1="{base_y}" x2="{W - 64}" y2="{base_y}" stroke="{t['hair']}" stroke-width="1.5"/>
{chr(10).join(chart)}
    <text x="64" y="{H - 14}" font-family="{MONO}" font-size="10" fill="{t['label']}">публичные репозитории · {esc(LOGIN)} · обновлено {stats['generated']}</text>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
</svg>"""


def main() -> None:
    token = os.environ.get("GITHUB_TOKEN", "")
    if not token:
        sys.exit("GITHUB_TOKEN is required (workflow passes secrets.GITHUB_TOKEN; locally: gh auth token)")
    stats = collect(token, dt.date.today())
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        (OUT / f"commits-{theme}.svg").write_text(card(theme, stats), encoding="utf-8")
        print(f"wrote assets/commits-{theme}.svg (total={stats['total']})")


if __name__ == "__main__":
    main()
