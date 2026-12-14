import math

import sand3d as s3d


def slotted_rail_alone():
    b0 = slotted_rail_body()
    return s3d.assembly("slotted_rail_alone", b0)


def slotted_rail_body():
    return s3d.group(
        "slotted_rail_body",
        s3d.transform(slotted_rail("slotted_rail"), x=0, y=0, z=20.64, rx=0, ry=0, rz=0),
    )


def slotted_rail(
    name,
    w=32.13,
    length=103.63,
    h=41.28,
    neck=20.06,
    bevel=2.54,
    shoulder=3.81,
    foot=5.08,
    bore=10.92,
):
    x = w / 2
    z = h / 2
    n = neck / 2
    outline = s3d.poly(
        [
            (-x, -z),
            (-x, -0.32),
            (-n - shoulder / 2, shoulder),
            (-n, shoulder),
            (-n, z - bevel),
            (-n + bevel, z),
            (n - bevel, z),
            (n, z - bevel),
            (n, shoulder),
            (n + shoulder / 2, shoulder),
            (x, -0.32),
            (x, -z),
        ]
    )
    rail = s3d.at(s3d.extrude(name, outline, length, both=True), rx=90)
    rail = bottom_tracks(rail, length, h, foot)
    rail = axial_bores(rail, length, bore)
    return end_reliefs(rail, w, length, h)


def bottom_tracks(rail, length, h, depth):
    rail = rectangular_relief(rail, 7.92, -length / 2, length / 2, -h / 2, -h / 2 + depth, x=-8.93)
    return rectangular_relief(
        rail, 8.89, -length / 2, length / 2, -h / 2, -h / 2 + depth + 1.27, x=8.445
    )


def axial_bores(rail, length, bore):
    s3d.hole(rail, bore, depth=63.5, on=s3d.Frame((0, length / 2, 11.11), normal=(0, 1, 0)))
    s3d.hole(rail, 8.13, depth=40.13, on=s3d.Frame((0, length / 2 - 63.5, 11.11), normal=(0, 1, 0)))
    s3d.hole(rail, 1.7, depth=62.15, on=s3d.Frame((0.01, 26.415, -13.91), normal=(0, 1, 0)))
    s3d.hole(rail, 6.35, depth=6.35, on=s3d.Frame((0, length / 2, -0.7), normal=(0, 1, 0)))
    return rail


def end_reliefs(rail, w, length, h):
    rail = rectangular_relief(rail, 6.76, -length / 2, -25.15, 11.11, h / 2)
    rail = rectangular_relief(rail, w, -length / 2, -38.4, -h / 2, 3.81)
    rail = rectangular_relief(rail, w, -38.4, -35.74, -h / 2, -7.02)
    rail = rectangular_relief(rail, w, -35.74, -35.24, -h / 2, -13.91)
    rail = rectangular_relief(rail, 16.9, 32.77, length / 2, -h / 2, -6.49)
    s3d.hole(rail, 12.7, depth=14.15, on=s3d.grid(2, 1, 4.2, on=s3d.Frame((0, 32.77, -6.49))))
    width = w / 2 - 5.07
    return rectangular_relief(rail, width, -38.4, -6.65, -14.29, -7.02, x=-(w / 2 + 5.07) / 2)


def rectangular_relief(rail, width, start, end, bottom, top, x=0):
    tool = s3d.at(
        s3d.extrude("relief", s3d.rect(width, end - start), top - bottom),
        x=x,
        y=(start + end) / 2,
        z=bottom,
    )
    return s3d.cut(rail, tool)
