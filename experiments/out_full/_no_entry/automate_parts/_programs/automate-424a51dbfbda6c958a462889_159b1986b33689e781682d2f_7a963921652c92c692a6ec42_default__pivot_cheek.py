import math

import sand3d as s3d


def pivot_cheek_alone():
    b0 = pivot_cheek_body()
    return s3d.assembly("pivot_cheek_alone", b0)


def pivot_cheek_body():
    return s3d.group(
        "pivot_cheek_body",
        s3d.transform(pivot_cheek("pivot_cheek"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def pivot_cheek(
    name,
    width=90,
    depth=90,
    height=35,
    plate_t=15,
    rail_w=15,
    tongue_w=10,
    tongue_t=5,
    pivot_d=24,
    pivot_y=-23,
    hole_d=5,
    hole_pitch=23.33,
    hole_y=24.685,
    hole_z=7.88,
):
    base = s3d.at(
        s3d.extrude(name, s3d.rect(width, depth / 3), plate_t, both=True),
        y=-depth / 3,
        z=(plate_t - height) / 2,
    )
    base = add_rails(base, width, depth, height, plate_t, rail_w, tongue_w, tongue_t)
    s3d.hole(base, pivot_d, on=s3d.Frame((0, pivot_y, -height / 2 + plate_t)), depth=plate_t)
    drill_cheek(base, width, rail_w, hole_d, hole_pitch, hole_y, hole_z)
    return base


def add_rails(ob, width, depth, height, plate_t, rail_w, tongue_w, tongue_t):
    rail = s3d.at(
        s3d.extrude("rail", s3d.rect(rail_w, depth * 2 / 3), plate_t, both=True),
        x=-width / 2 + rail_w / 2,
        y=depth / 6,
        z=(plate_t - height) / 2,
    )
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(tongue_w, depth * 2 / 3), tongue_t, both=True),
        x=-width / 2 + rail_w + tongue_w / 2,
        y=depth / 6,
        z=-height / 2 + plate_t / 2,
    )
    other = s3d.transform(s3d.copy(tongue), mirror="x")
    cheek = s3d.at(
        s3d.extrude("cheek", s3d.rect(rail_w, depth / 2), height - plate_t, both=True),
        x=width / 2 - rail_w / 2,
        y=depth / 4,
        z=plate_t / 2,
    )
    return s3d.join(ob, rail, twin, tongue, other, cheek)


def drill_cheek(ob, width, rail_w, diameter, pitch, y, z):
    frame = s3d.Frame((width / 2, y, z), normal=(1, 0, 0), up=(0, 0, 1))
    s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame), depth=rail_w)
