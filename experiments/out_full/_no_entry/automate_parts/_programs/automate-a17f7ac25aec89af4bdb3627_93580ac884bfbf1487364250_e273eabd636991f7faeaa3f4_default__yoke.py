import math

import sand3d as s3d


def yoke_alone():
    b0 = yoke_body()
    return s3d.assembly("yoke_alone", b0)


def yoke_body():
    return s3d.group(
        "yoke_body",
        s3d.transform(yoke("yoke"), x=0, y=0, z=76.83, rx=0, ry=0, rz=0),
    )


def yoke(
    name,
    w=88.9,
    d=50.8,
    h=153.67,
    inner_d=50.8,
    shaft_d=30.48,
    hole_d=19.05,
    pitch=69.85,
    crown=-13.34,
    pin_z=-51.44,
    stem_l=48.41,
):
    bottom = -h / 2
    outer_r = w / 2
    inner_r = inner_d / 2
    wall = (w - inner_d) / 2
    body = s3d.at(s3d.cylinder(name, w, d), y=d / 2, z=crown, rx=90)
    leg = s3d.extrude("leg", s3d.rect(wall, d), crown - bottom, both=True)
    leg = s3d.at(leg, x=-pitch / 2, z=(bottom + crown) / 2)
    other = s3d.transform(s3d.copy(leg), mirror="x")
    s3d.join(body, leg, other)
    opening = s3d.extrude("opening", s3d.rect(inner_d, d + 2), crown - bottom, both=True)
    opening = s3d.at(opening, z=(bottom + crown) / 2)
    s3d.cut(body, opening)
    s3d.hole(body, inner_d, on=s3d.Frame((0, -d / 2, crown), (0, -1, 0)))
    round_fork_ends(body, w, d, crown + outer_r, pin_z)
    stem = s3d.at(s3d.cylinder("stem", shaft_d, stem_l), z=h / 2 - stem_l)
    s3d.join(body, stem)
    pin_bores(body, hole_d, pitch, pin_z)
    return body


def round_fork_ends(ob, width, depth, top, pin_z):
    profile = s3d.poly(
        [
            (-depth / 2, top),
            (-depth / 2, pin_z),
            s3d.arc(center=(0, pin_z), r=depth / 2, start=180, end=360),
            (depth / 2, top),
        ]
    )
    envelope = s3d.extrude(
        "rounded ends", profile, width, on=s3d.Frame((-width / 2, 0, 0), (1, 0, 0), up=(0, 0, 1))
    )
    return s3d.intersect(ob, envelope)


def pin_bores(ob, diameter, pitch, height):
    return s3d.hole(ob, diameter, on=s3d.Frame((-pitch, 0, height), (-1, 0, 0)))
