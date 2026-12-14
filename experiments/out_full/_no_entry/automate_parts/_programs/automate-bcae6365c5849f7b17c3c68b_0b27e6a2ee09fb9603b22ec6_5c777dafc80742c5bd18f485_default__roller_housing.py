import math

import sand3d as s3d


def roller_housing_alone():
    b0 = roller_housing_body()
    return s3d.assembly("roller_housing_alone", b0)


def roller_housing_body():
    return s3d.group(
        "roller_housing_body",
        s3d.transform(roller_housing("roller_housing"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def roller_housing(
    name,
    w=67,
    d=33,
    h=35,
    t=1,
    hole_d=8,
    hole_pitch=52,
    slot_width=10,
    tooth_pitch=3,
    tooth_depth=1.5,
    bore_z=0.25,
):
    housing = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    housing = s3d.shell(housing, t, open="top")
    housing = bottom_slot(housing, w - 4 * t, slot_width, t, h, tooth_pitch, tooth_depth)
    housing = side_bores(housing, hole_d, hole_pitch, d, t, bore_z)
    return housing


def bottom_slot(ob, length, width, t, height, pitch, depth):
    frame = s3d.Frame((0, 0, -height / 2), normal=(0, 0, 1))
    tool = s3d.at(s3d.extrude("slot", s3d.rect(length, width), t), on=frame)
    ob = s3d.cut(ob, tool)
    tooth = s3d.extrude("tooth", s3d.poly([(-pitch / 2, 0), (pitch / 2, 0), (0, -depth)]), t)
    teeth = s3d.at(tooth, on=s3d.grid(round(length / pitch), 1, pitch), y=width / 2, z=-height / 2)
    return s3d.join(ob, teeth)


def side_bores(ob, diameter, pitch, depth, wall, z):
    frame = s3d.Frame((0, -depth / 2, z), normal=(0, -1, 0))
    return s3d.hole(ob, diameter, depth=wall, on=s3d.grid(2, 1, pitch, on=frame))
