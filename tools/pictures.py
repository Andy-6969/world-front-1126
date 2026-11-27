"""Geometric illustrations for the five main stories."""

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


def gaza(w, h):
    buildings = ('<path d="M16 54V23h31l8 11v20m5 0V12h32v42m7 0V30h24v24" '
                 'fill="#9f7059" stroke="#60443c" stroke-width="3"/>'
                 '<path d="M26 33h9m-9 10h9m37-20h9m-9 11h9m-9 11h9m28-5h7" '
                 'stroke="#f9e5bf" stroke-width="4"/>')
    return svg(w, h, buildings, "#edcfb7")


def storm(w, h):
    clouds = ('<path d="M18 35a12 12 0 0 1 12-12 20 20 0 0 1 35-5 '
              '15 15 0 0 1 17 20H25z" fill="#394966"/>'
              '<path d="M29 44l-8 12m29-12l-8 12m29-12l-8 12" '
              'stroke="#397cb6" stroke-width="5" stroke-linecap="round"/>')
    return svg(w, h, clouds, "#dae8f4")


DRAW = {"summit": summit, "health": health, "kuwait": kuwait, "gaza": gaza, "storm": storm}
