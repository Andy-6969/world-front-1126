"""Geometric illustrations for the regional leads."""

NAVY = "#14213d"
GOLD = "#ffd23f"


def svg(w, h, body, bg):
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" '
            f'aria-hidden="true"><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')


def summit(w, h):
    # The EU circle of stars and a yellow-blue flag.
    import math
    stars = []
    for i in range(12):
        angle = i * math.tau / 12
        x, y = 36 + 23 * math.sin(angle), h / 2 - 23 * math.cos(angle)
        stars.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.5" fill="{GOLD}"/>')
    flag = ('<path d="M75 16h42v16H75z" fill="#2563a3"/>'
            '<path d="M75 32h42v16H75z" fill="#ffd23f"/>')
    return svg(w, h, "".join(stars) + flag, "#243a66")


def health(w, h):
    shield = ('<path d="M26 10h60v25c0 12-14 22-30 28-16-6-30-16-30-28z" fill="#176b52"/>'
              '<path d="M50 19h12v12h12v12H62v12H50V43H38V31h12z" fill="#fffdf7"/>')
    return svg(w, h, shield, "#cee4d6")


def kuwait(w, h):
    flag = ('<path d="M20 14h74v13H20z" fill="#007c51"/>'
            '<path d="M20 27h74v13H20z" fill="#fff"/>'
            '<path d="M20 40h74v13H20z" fill="#c9323b"/>'
            '<path d="M20 14l24 13v13L20 53z" fill="#14213d"/>')
    return svg(w, h, flag, "#f3e0cf")



def storm(w, h):
    clouds = ('<path d="M18 35a12 12 0 0 1 12-12 20 20 0 0 1 35-5 '
              '15 15 0 0 1 17 20H25z" fill="#394966"/>'
              '<path d="M29 44l-8 12m29-12l-8 12m29-12l-8 12" '
              'stroke="#397cb6" stroke-width="5" stroke-linecap="round"/>')
    return svg(w, h, clouds, "#dae8f4")


DRAW = {"summit": summit, "health": health, "kuwait": kuwait, "storm": storm}

# Silhouettes drawn for the narrow tiles. Each has a solid fill at thumbnail size.
SILHOUETTES = {
    "trade": '<path d="M4 9h14V5l7 7-7 7v-4H4zm20 11H10v-4l-7 7 7 7v-4h14z"/>',
    "people": '<path d="M6 12a5 5 0 1 1 0 .1m10 0a5 5 0 1 1 0 .1M2 28v-4a7 7 0 0 1 14 0v4zm16 0v-4c0-2-1-4-2-5a7 7 0 0 1 13 5v4z"/>',
    "book": '<path d="M3 6q6-2 12 2 6-4 12-2v19q-6-2-12 2-6-4-12-2zm11 4v13h2V10z"/>',
    "ballot": '<path d="M4 15h22l2 5v8H2v-8zm4 2v2h14v-2zM12 4l11 4-4 7-11-4z"/>',
}


def feature_art(topic, color, width, height):
    shape = SILHOUETTES[topic]
    mark = (f'<g transform="translate(9 5) scale(1.72)" fill="#fffdf7" '
            f'fill-rule="evenodd">{shape}</g>')
    return svg(width, height, mark, color)
