import json
import math
import os
import sys


def projector(w, h):
    lon0, lon1, lat0, lat1 = -168.0, 190.0, -56.0, 76.0

    def p(lon, lat):
        if lon < lon0:
            lon += 360
        x = (lon - lon0) / (lon1 - lon0) * w

        def m(a):  # a light Miller-style stretch so Europe is not squashed
            return 1.25 * math.log(math.tan(math.pi / 4 + 0.4 * math.radians(a)))
        y = (m(lat1) - m(lat)) / (m(lat1) - m(lat0)) * h
        return x, y

    return p


def land_paths(w, h):
    ne = os.environ.get("NE_DIR")
    if not ne:
        sys.exit("set NE_DIR to a folder holding ne_110m_land.geojson")
    with open(os.path.join(ne, "ne_110m_land.geojson"), encoding="utf-8") as f:
        geo = json.load(f)
    proj = projector(w, h)
    out = []
    for feat in geo["features"]:
        g = feat["geometry"]
        polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        for poly in polys:
            pts, last = [], None
            for lon, lat in poly[0]:
                if lat < -58:
                    continue
                x, y = proj(lon, lat)
                if last is None or abs(x - last[0]) + abs(y - last[1]) > 0.8:
                    pts.append(f"{x:.1f},{y:.1f}")
                    last = (x, y)
            if len(pts) > 2:
                out.append("M" + " L".join(pts) + "Z")
    return " ".join(out)


