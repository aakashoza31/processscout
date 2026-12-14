import math

import sand3d as s3d


def mounting_hook_alone():
    b0 = mounting_hook_body()
    return s3d.assembly("mounting_hook_alone", b0)


def mounting_hook_body():
    return s3d.group(
        "mounting_hook_body",
        s3d.transform(mounting_hook("mounting_hook"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def mounting_hook(
    name,
    w=27.49,
    d=26.45,
    t=6.35,
    rod_r=3.81,
    leg=12.7,
    bend_r=9.52,
    inner_ring=17.78,
    outer_ring=19.33,
):
    cy = -d / 2 + leg
    offset = rod_r - t / 2
    stem = s3d.extrude(name, lens_section(rod_r, offset, offset), leg)
    stem = s3d.at(stem, rx=90, x=-bend_r, y=cy)
    mid = (inner_ring + outer_ring) / 4
    half = (outer_ring - inner_ring) / 4
    bend = s3d.revolve("bend", lens_section(rod_r, half, offset, x=mid), angle=180)
    bend = s3d.at(bend, x=mid - bend_r, y=cy)
    return s3d.join(stem, bend)


def lens_section(r, cx, cy, x=0):
    a = math.degrees(math.asin(cy / r))
    b = math.degrees(math.acos(cx / r))
    return s3d.poly(
        [
            s3d.arc(center=(x - cx, -cy), r=r, start=a, end=b),
            s3d.arc(center=(x + cx, -cy), r=r, start=180 - b, end=180 - a),
            s3d.arc(center=(x + cx, cy), r=r, start=180 + a, end=180 + b),
            s3d.arc(center=(x - cx, cy), r=r, start=360 - b, end=360 - a),
        ]
    )
