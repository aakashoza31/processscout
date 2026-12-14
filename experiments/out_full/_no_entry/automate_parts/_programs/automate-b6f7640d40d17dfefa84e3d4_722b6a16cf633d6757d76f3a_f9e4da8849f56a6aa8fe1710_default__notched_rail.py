import math

import sand3d as s3d


def notched_rail_alone():
    b0 = notched_rail_body()
    return s3d.assembly("notched_rail_alone", b0)


def notched_rail_body():
    return s3d.group(
        "notched_rail_body",
        s3d.transform(notched_rail("notched_rail"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def notched_rail(
    name,
    length=150,
    depth=30,
    height=20,
    notch_pitch=26,
    notch_width=14,
    notch_depth=5,
    bore_d=2.9,
    bore_length=8,
    bore_y=-12,
    bore_z=7.55,
):
    rail = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    notch_pattern(rail, depth, height, notch_pitch, notch_width, notch_depth)
    cross_bore(
        rail,
        bore_d,
        bore_length,
        -notch_pitch * 2 - (notch_pitch - notch_width) / 2,
        bore_y,
        bore_z,
    )
    return rail


def notch_pattern(rail, depth, height, pitch, width, recess):
    frames = s3d.grid(6, 1, pitch, on=s3d.Frame((0, 0, height / 2)))
    return s3d.pocket(rail, s3d.rect(width, depth), depth=recess, on=frames)


def cross_bore(rail, diameter, length, x, y, z):
    return s3d.hole(rail, diameter, depth=length, on=s3d.Frame((x, y, z), normal=(-1, 0, 0)))
