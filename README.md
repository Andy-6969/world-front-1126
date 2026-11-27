# The World in One Day · 26 November 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![Rank](https://make.fun/badge/news-image-20261126/Andy-6969/world-front-1126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard)
[![Reward](https://make.fun/badge/news-image-20261126/Andy-6969/world-front-1126/reward.svg)](https://make.fun/bounty/news-image-20261126)

A single illustrated front page covering 41 developments across eight regions on Thursday 26 November 2026 UTC. The [source ledger](docs/sources.md) records the reporting behind each headline.

![The 26 November world front page](entry.png)

## Build and run

The contest runs `node main.ts` offline and writes the included image to `/output/entry.png`. Set `MAKEFUN_OUTPUT_DIR` to choose a local output folder.

To regenerate the PNG on Windows, install Python with Pillow and Google Chrome. Point `NE_DIR` at a folder containing Natural Earth’s public-domain [110m land GeoJSON](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson) and run `./tools/render.ps1` in PowerShell. The renderer also produces local previews at 300 and 480 pixels. The illustrations are drawn in SVG and the page uses the layout and map projection from this project’s 24 November edition.

[MIT License](LICENSE)
