import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=29.3, rx=0, ry=0, rz=0),
    )


def part_a(
    name,
    w=57,
    d=57,
    h=58.6,
    base=5,
    boss_h=1.6,
    boss_d=38,
    corner=10,
    bore=6.35,
    mounting=5.1,
    counterbore=11,
    counter_depth=6,
):
    z_base = -h / 2 + boss_h
    flange = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=corner / 2), base), z=z_base)
    mounting_holes(flange, mounting, w - corner, base)
    outline = relieved_outline(w, d, corner)
    body = s3d.at(s3d.extrude("body", outline, h - boss_h - base), z=z_base + base)
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), z=-h / 2)
    part = s3d.join(flange, body, boss)
    axial_bore(part, bore, counterbore, counter_depth)
    return part


def relieved_outline(w, d, corner):
    x = w / 2
    y = d / 2
    r = corner / 2
    a = x - corner
    b = y - corner
    return s3d.poly(
        [
            (x, -b),
            (x, b),
            (x - r, b),
            s3d.arc(center=(x - r, y - r), r=r, start=270, end=180),
            (a, y),
            (-a, y),
            (-a, y - r),
            s3d.arc(center=(-x + r, y - r), r=r, start=0, end=-90),
            (-x, b),
            (-x, -b),
            (-x + r, -b),
            s3d.arc(center=(-x + r, -y + r), r=r, start=90, end=0),
            (-a, -y),
            (a, -y),
            (a, -y + r),
            s3d.arc(center=(x - r, -y + r), r=r, start=180, end=90),
        ]
    )


def mounting_holes(part, diameter, pitch, depth):
    return s3d.hole(
        part, diameter, depth=depth, on=s3d.grid(2, 2, pitch, pitch, on=part.face("top"))
    )


def axial_bore(part, diameter, cbore_d, cbore_depth):
    return s3d.hole(part, diameter, cbore=(cbore_d, cbore_depth), on=part.face("+Z"))
