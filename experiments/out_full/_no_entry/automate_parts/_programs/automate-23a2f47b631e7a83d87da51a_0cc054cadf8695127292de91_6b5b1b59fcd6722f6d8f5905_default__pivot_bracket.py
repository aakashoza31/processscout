import math

import sand3d as s3d


def pivot_bracket_alone():
    b0 = pivot_bracket_body()
    return s3d.assembly("pivot_bracket_alone", b0)


def pivot_bracket_body():
    return s3d.group(
        "pivot_bracket_body",
        s3d.transform(pivot_bracket("pivot_bracket"), x=0, y=0, z=8.63, rx=0, ry=0, rz=0),
    )


def pivot_bracket(
    name,
    w=24.4,
    d=17.4,
    h=17.26,
    spine=9,
    gap=10,
    bore=3,
    pitch=9,
    nut_d=6.5,
    nut_depth=3,
    pin_d=4,
    pin_x=7.55,
):
    inner_x = -w / 2 + spine
    profile = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, -gap / 2),
            (inner_x, -gap / 2),
            (inner_x, gap / 2),
            (w / 2, gap / 2),
            (w / 2, h / 2),
            (-w / 2, h / 2),
        ]
    )
    part = s3d.extrude(name, profile, d, both=True, on=s3d.Frame(normal=(0, -1, 0)))
    mounting_holes(part, w, spine, bore, pitch, nut_d, nut_depth)
    pivot_holes(part, h, gap, pin_d, pin_x)
    return part


def mounting_holes(part, w, spine, bore, pitch, nut_d, nut_depth):
    rear = s3d.Frame(origin=(-w / 2, 0, 0), normal=(-1, 0, 0))
    s3d.hole(part, bore, depth=spine, on=s3d.grid(2, 1, pitch, on=rear))
    front = s3d.Frame(origin=(-w / 2 + spine, 0, 0), normal=(1, 0, 0))
    s3d.pocket(part, s3d.polygon(6, nut_d), depth=nut_depth, on=s3d.grid(2, 1, pitch, on=front))


def pivot_holes(part, h, gap, pin_d, pin_x):
    s3d.hole(part, pin_d, depth=(h - gap) / 2, on=s3d.Frame(origin=(pin_x, 0, h / 2)))
    s3d.hole(
        part, pin_d, depth=(h - gap) / 2, on=s3d.Frame(origin=(pin_x, 0, -h / 2), normal=(0, 0, -1))
    )
