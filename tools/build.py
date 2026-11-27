"""Render the dated edition with the front-page layout from 24 November."""
from collections import Counter
from html import escape
from pathlib import Path

from pictures import DRAW, feature_art
from stories import BRIEFS, DATE, LEADS, REGIONS, TIMELINE
from worldmap import land_paths, projector


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
CSS = (Path(__file__).with_name("front.css")).read_text(encoding="utf-8")
STORIES = LEADS + BRIEFS
DESKS = [("na", "ea", "oc"), ("eu", "la"), ("me", "af", "sa")]
HEROES = {
    "na": ("US", "storm", "NEARLY 1M LOSE POWER"),
    "ea": ("China", "trade", "TARIFF PUSHBACK"),
    "oc": ("NZ", "people", "WAGE STRIKE"),
    "eu": ("Brussels", "summit", "€45BN LOAN"),
    "la": ("Argentina", "ballot", "2027 PRIMARIES"),
    "me": ("Kuwait", "kuwait", "IRAN DENIES ROLE"),
    "af": ("DR Congo", "health", "12,021 EBOLA CASES"),
    "sa": ("India", "book", "CONSTITUTION DAY"),
}
SHORT_HEADLINES = {
    "S Korea": "Rates rise to 3.25%",
    "Bangkok": "Bangkok oil blast",
    "Gaza": "Gaza: 10 killed",
    "Ukraine": "Kyiv warns of grid raid",
    "Russia": "Lukoil assets deal",
    "Geneva": "Chess G3 draw",
    "S Africa": "Farm case delayed",
    "Kenya": "Ebola hub blocked",
    "G-Bissau": "Bissau vote: 2028",
    "Nigeria": "Plateau toll: 16",
    "Ethiopia": "Sudan talks urged",
    "W Bank": "Jaloud footings hit",
    "Aceh": "Aceh flood aid lags",
    "Dhaka": "Dhaka tear gas",
    "Iran": "Iran: US contact",
    "Majuro": "Japan–Majuro pact",
    "Venezuela": "Venezuela refinery fire",
    "Bologna": "Britain in Davis SF",
    "Saudi": "Jazan refinery hit",
    "US": "Trump: Putin pull back",
    "AUS": "AUS capex +12.2%",
}


def tag(story):
    return f'<span class="tag {story.status.lower()}">{story.status}</span>'


def lead_html(story, banner):
    drawing = DRAW[story.art](320, 64) if story.art in DRAW else feature_art(
        story.art, REGIONS[story.region][1], 320, 64
    )
    return (f'<article class="lead"><div class="pic">{drawing}'
            f'<div class="over">{tag(story)}<b>{escape(banner)}</b></div></div>'
            f'<h3>{escape(story.headline)}</h3></article>')


def brief_html(story):
    headline = SHORT_HEADLINES.get(story.place, story.headline)
    return f'<li class="brief"><p>{escape(headline)}</p>{tag(story)}</li>'


def desk(region):
    name, color = REGIONS[region]
    place, illustration, banner = HEROES[region]
    peers = [story for story in STORIES if story.region == region]
    hero = next(story for story in peers if story.place == place and story.art == illustration)
    briefs = "".join(brief_html(story) for story in peers if story is not hero)
    return (f'<section class="desk" style="--region:{color}"><h2>{name}</h2>'
            f'{lead_html(hero, banner)}<ul>{briefs}</ul></section>')


def world_map(width, height):
    project = projector(width, height)
    marks = []
    for story in BRIEFS + LEADS:
        x, y = project(story.lon, story.lat)
        color = REGIONS[story.region][1]
        radius = 6 if story in LEADS else 4
        marks.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius}" fill="{color}" '
                     f'stroke="#fffdf7" stroke-width="1.5"><title>{escape(story.place)} · '
                     f'{escape(story.headline)}</title></circle>')
    return (f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" '
            f'role="img" aria-label="World map of the day\'s stories">'
            f'<rect width="{width}" height="{height}" fill="#dae7f1"/>'
            f'<path d="{land_paths(width, height)}" fill="#e8dabd" stroke="#b19b74" stroke-width="1"/>'
            + "".join(marks) + "</svg>")


def page():
    regions = Counter(story.region for story in STORIES)
    events = "".join(f'<span><b>{time}</b> {escape(label)}</span>' for time, label in TIMELINE)
    atlas = f'<section class="mapbox"><h2>WHERE IT HAPPENED</h2>{world_map(321, 148)}</section>'
    columns = []
    for i, column in enumerate(DESKS):
        content = "".join(desk(region) for region in column)
        if i == 1:
            content += atlas
        columns.append(f'<div class="column">{content}</div>')
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{DATE}</title><style>{CSS}</style></head>
<body>
<header>
  <div class="top"><span>THE WORLD IN ONE DAY</span>
    <span><b>{len(LEADS) + len(BRIEFS)} STORIES</b> · {len(regions)} REGIONS</span></div>
  <h1>{DATE[:-5]} <span>{DATE[-4:]}</span></h1>
  <div class="tl"><strong>UTC</strong>{events}</div>
</header>
<main>
  {''.join(columns)}
</main>
<footer>
  <div class="check"><b>DATE CHECK</b> New events and first reports · 26 Nov UTC</div>
  <div class="sources"><b>SOURCES</b> AP · Reuters · national agencies · docs/sources.md</div>
</footer>
<script>
if (location.search === "?audit") {{
  const labels = [...document.querySelectorAll("h1,h2,h3,.over b,.tag,.tl span,.tl strong,.brief p,footer div,.top span")];
  const failures = labels.flatMap(el => {{
    const bounds = el.getBoundingClientRect();
    const font = parseFloat(getComputedStyle(el).fontSize);
    const text = document.createRange();
    text.selectNodeContents(el);
    const ink = text.getBoundingClientRect();
    const column = el.closest(".column")?.getBoundingClientRect();
    const footer = document.querySelector("footer").getBoundingClientRect();
    if (font * 480 / 1024 < 13 || bounds.bottom > 1024 ||
        ink.left < bounds.left - 1 || ink.right > bounds.right + 1 || ink.right > 1024 ||
        (column && (ink.right > column.right + 1 || bounds.bottom > footer.top))) {{
      return [{{text: el.closest(".brief")?.textContent || el.textContent, font, bottom: bounds.bottom, right: ink.right, width: bounds.width}}];
    }}
    return [];
  }});
  document.body.dataset.audit = JSON.stringify({{failures, bottom: document.querySelector("footer").getBoundingClientRect().bottom,
    stories: document.querySelectorAll(".lead,.brief").length, pins: document.querySelectorAll(".mapbox circle").length}});
}}
</script>
</body></html>"""


def source_notes():
    sections = [
        "# Sources and UTC date check",
        "",
        "Each line identifies a development that happened or was first reported on 26 November 2026 UTC.",
        "",
        "- **CONFIRMED** marks a documented event, published count, result, or on-record statement.",
        "- **CLAIM** attributes an account, prediction, or detail that was disputed or not independently confirmed.",
        "- **PROPOSED** marks a bill, bid, or plan that still needed a decision.",
        "",
        "The timeline gives first publication times for the AP reports it names, in UTC.",
        "The 25 November Macy’s parade delay announcement and Puerto Rico electricity ruling are outside the edition.",
        "",
    ]
    for number, story in enumerate(LEADS + BRIEFS, 1):
        sections.append(f"{number}. **{story.place} · {story.status}.** {story.detail} [{story.outlet}]({story.url})")
    sections += ["", "Map geometry from [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/), public domain.", ""]
    return "\n".join(sections)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "front.html").write_text(page(), encoding="utf-8", newline="\n")
    (ROOT / "docs" / "sources.md").write_text(source_notes(), encoding="utf-8", newline="\n")
    print(f"{DATE}: {len(LEADS) + len(BRIEFS)} stories, {len(REGIONS)} regions")
