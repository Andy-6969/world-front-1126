"""Render the dated edition with the front-page layout from 24 November."""
from collections import Counter
from html import escape
from pathlib import Path

from pictures import DRAW
from stories import BRIEFS, DATE, LEADS, REGIONS, TIMELINE
from worldmap import land_paths, projector


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
CSS = (Path(__file__).with_name("front.css")).read_text(encoding="utf-8")


def tag(story):
    return f'<span class="tag {story.status.lower()}">{story.status}</span>'


def meta(story):
    color = REGIONS[story.region][1]
    return (f'<div class="meta"><span class="place" style="color:{color}">'
            f'{escape(story.place)}</span>{tag(story)}</div>')


def lead_html(story, width):
    return (f'<article class="lead"><div class="pic">{DRAW[story.art](width, 64)}'
            f'<b class="over">{escape(story.banner)}</b></div>'
            f'<h2>{escape(story.headline)}</h2>{meta(story)}</article>')


def brief_html(story):
    return (f'<li class="brief"><div class="brief-body">{meta(story)}'
            f'<p>{escape(story.headline)}</p></div></li>')


def world_map(width, height):
    project = projector(width, height)
    marks = []
    for story in BRIEFS + LEADS:
        x, y = project(story.lon, story.lat)
        color = REGIONS[story.region][1]
        radius = 6 if story.art else 4
        marks.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius}" fill="{color}" '
                     f'stroke="#fffdf7" stroke-width="1.5"><title>{escape(story.place)} · '
                     f'{escape(story.headline)}</title></circle>')
    return (f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" '
            f'role="img" aria-label="World map of the day\'s stories">'
            f'<rect width="{width}" height="{height}" fill="#dae7f1"/>'
            f'<path d="{land_paths(width, height)}" fill="#e8dabd" stroke="#b19b74" stroke-width="1"/>'
            + "".join(marks) + "</svg>")


def page():
    regions = Counter(story.region for story in LEADS + BRIEFS)
    events = "".join(f'<span><b>{time}</b> {escape(label)}</span>' for time, label in TIMELINE)
    leads = "".join(lead_html(story, 320) for story in LEADS[:3])
    briefs = [brief_html(story) for story in BRIEFS]
    per_column = (len(briefs) + 3) // 4
    columns = "".join(
        "<ul>" + "".join(briefs[i:i + per_column]) + "</ul>"
        for i in range(0, len(briefs), per_column)
    )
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
  <section class="leads" aria-label="Lead stories">{leads}</section>
  <section class="secondary" aria-label="World map and more lead stories">
    {lead_html(LEADS[3], 275)}
    <div class="mapbox">{world_map(424, 142)}</div>
    {lead_html(LEADS[4], 275)}
  </section>
  <section class="briefs" aria-label="Regional briefs">{columns}</section>
</main>
<footer>
  <div class="check"><b>DATE CHECK</b> 26 Nov UTC · Macy’s delay announcement was 25 Nov</div>
  <div class="sources"><b>SOURCES</b> AP · Reuters · national agencies · docs/sources.md</div>
</footer>
<script>
if (location.search === "?audit") {{
  const labels = [...document.querySelectorAll("h1,h2,.over,.meta span,.tl span,.tl strong,.brief p,footer div,.top span")];
  const failures = labels.flatMap(el => {{
    const bounds = el.getBoundingClientRect();
    const font = parseFloat(getComputedStyle(el).fontSize);
    const text = document.createRange();
    text.selectNodeContents(el);
    const ink = text.getBoundingClientRect();
    if (font * 480 / 1024 < 13 || bounds.bottom > 1024 ||
        ink.left < bounds.left - 1 || ink.right > bounds.right + 1 || ink.right > 1024) {{
      return [{{text: el.textContent, font, bottom: bounds.bottom, right: ink.right, width: bounds.width}}];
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
