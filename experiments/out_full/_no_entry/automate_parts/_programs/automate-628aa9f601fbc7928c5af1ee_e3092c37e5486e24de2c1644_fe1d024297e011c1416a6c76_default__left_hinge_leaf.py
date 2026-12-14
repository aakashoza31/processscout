import math

import sand3d as s3d


def left_hinge_leaf_alone():
    b0 = left_hinge_leaf_body()
    return s3d.assembly("left_hinge_leaf_alone", b0)


def left_hinge_leaf_body():
    return s3d.group(
        "left_hinge_leaf_body",
        s3d.transform(left_hinge_leaf("left_hinge_leaf"), x=0, y=0, z=3.9, rx=0, ry=0, rz=0),
    )


def left_hinge_leaf(name, w=29.31, length=2438.4, h=7.81):
    t = h / 5.125
    knuckle_d = h
    pitch = length / 48
    sheet_w = w - knuckle_d
    sheet = s3d.at(
        s3d.extrude("leaf sheet", s3d.rect(sheet_w, length), t, both=True),
        x=knuckle_d / 2,
        z=-h / 2 + t / 2,
    )
    rings = s3d.at(s3d.tube("knuckle", knuckle_d, knuckle_d - 2 * t, 25.4), rx=90, x=-10.75, z=0)
    rings = s3d.at(rings, on=s3d.grid(1, 48, 0, pitch))
    s3d.join(sheet, rings)
    return sheet
