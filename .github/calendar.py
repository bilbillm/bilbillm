"""Render GitHub's contributionCalendar JSON from stdin."""
from datetime import date
import json
from pathlib import Path
import sys

calendar = json.load(sys.stdin)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks = calendar["weeks"]
if not 52 <= len(weeks) <= 54:
    raise ValueError("Incomplete contribution calendar")
colors = ["223048", "42447a", "8064cf", "e273ce", "69f4ff"]
pitch = 910 / (len(weeks) - 1)
total = calendar["totalContributions"]
svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 976 207">',
    '<rect width="976" height="207" rx="12" fill="#111a2b"/>',
    '<g font-family="Arial,sans-serif" fill="#b8dcff" font-size="17">',
    f'<text x="24" y="32">{total:,} contributions</text>',
]
for column, week in enumerate(weeks):
    x = round(26 + pitch * column, 2)
    for day in week["contributionDays"]:
        when = date.fromisoformat(day["date"])
        y = 65 + day["weekday"] * 17.5
        if when.day == 1:
            svg.append(f'<text x="{x}" y="56" fill="#bec9dd" font-size="13">{when.month}月</text>')
        count = day["contributionCount"]
        color = colors[sum(count >= floor for floor in (1, 5, 16, 45))]
        svg.append(f'<rect x="{x}" y="{y}" width="14" height="14" rx="2" fill="#{color}"/>')
svg.append("</g></svg>")
Path("lights.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")
print(f"{total:,} contributions through {when}")
