import math

import sand3d as s3d


def top_guard_alone():
    b0 = top_guard_body()
    return s3d.assembly("top_guard_alone", b0)


def top_guard_body():
    return s3d.group(
        "top_guard_body",
        s3d.transform(top_guard("top_guard"), x=0, y=0, z=6.75, rx=0, ry=0, rz=0),
    )


def top_guard(
    name,
    w=35,
    d=35,
    h=13.5,
    bore_d=28.5,
    screw_d=2.75,
    wall=2,
    corner=4,
    bevel=3,
    rib=1.2,
    ellipse_width=7,
):
    body = s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True)
    s3d.chamfer(body, bevel, edges="top")
    cavity = s3d.extrude(
        "cavity", s3d.rect(w - 2 * wall, d - 2 * wall, r=corner - wall), h + wall, both=True
    )
    s3d.cut(body, cavity)
    lid = s3d.at(
        s3d.extrude("rim", s3d.rect(w - 2 * wall, d - 2 * wall, r=corner - wall), wall),
        z=h / 2 - wall,
    )
    s3d.hole(lid, bore_d)
    band = elliptical_band(bore_d, ellipse_width, rib, wall)
    bands = s3d.at(band, on=s3d.ring(4, 0, angle=180 - 45), z=h / 2 - wall)
    s3d.join(lid, bands)
    s3d.join(body, lid)
    s3d.hole(
        body, screw_d, on=s3d.grid(2, 2, w - 2 * (corner + wall / 2), d - 2 * (corner + wall / 2))
    )
    return body


def elliptical_band(length, width, rib, height):
    band = s3d.extrude("ellipse rib", s3d.ellipse(length + rib, width), height)
    inner = s3d.extrude("ellipse opening", s3d.ellipse(length - rib, width - 2 * rib), height)
    return s3d.cut(band, inner)
