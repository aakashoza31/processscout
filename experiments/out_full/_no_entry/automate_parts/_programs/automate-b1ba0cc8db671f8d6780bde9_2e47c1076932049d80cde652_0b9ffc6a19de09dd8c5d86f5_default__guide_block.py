import math

import sand3d as s3d


def guide_block_alone():
    b0 = guide_block_body()
    return s3d.assembly("guide_block_alone", b0)


def guide_block_body():
    return s3d.group(
        "guide_block_body",
        s3d.transform(guide_block("guide_block"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def guide_block(
    name,
    width=10,
    depth=3.8,
    height=10,
    bore_d=2.5,
    corner=0.8,
    front_d=3.5,
    back_d=3.3,
    front_angle=26.57,
    back_angle=11.31,
):
    plate = s3d.extrude(name, s3d.rect(width, height, r=corner), depth, both=True)
    plate = countersunk_bore(plate, bore_d, front_d, back_d, front_angle, back_angle)
    return s3d.transform(plate, rx=90)


def countersunk_bore(ob, diameter, front_d, back_d, front_angle, back_angle):
    ob = s3d.hole(ob, diameter, on=ob.face("top"), csk=(front_d, 2 * front_angle))
    return s3d.hole(ob, diameter, on=ob.face("bottom"), csk=(back_d, 2 * back_angle))
