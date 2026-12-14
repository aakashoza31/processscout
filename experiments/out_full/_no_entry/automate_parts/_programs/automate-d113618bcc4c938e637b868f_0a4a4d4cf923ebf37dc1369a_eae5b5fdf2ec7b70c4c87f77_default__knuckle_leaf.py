import math

import sand3d as s3d


def knuckle_leaf_alone():
    b0 = knuckle_leaf_body()
    return s3d.assembly("knuckle_leaf_alone", b0)


def knuckle_leaf_body():
    return s3d.group(
        "knuckle_leaf_body",
        s3d.transform(knuckle_leaf("knuckle_leaf"), x=0, y=0, z=44.45, rx=0, ry=0, rz=0),
    )


def knuckle_leaf(name, w=49.98, t=11.06, h=88.9):
    plate_w = w - 11.06
    plate_t = 2.21
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(plate_w, plate_t), h, both=True), x=11.06 / 2, y=-1.895
    )
    mount_frames = [
        s3d.local(plate, x=x - 11.06 / 2, z=z, rx=90)
        for x, z in ((7.54, 35.71), (16.1, 0), (7.54, -35.71))
    ]
    s3d.hole(plate, 7.01, on=mount_frames)
    upper = s3d.at(s3d.tube("knuckle", 11.06, 5.94, 20.78), x=-19.46, z=9.15)
    lower = s3d.at(s3d.tube("knuckle", 11.06, 5.94, 20.78), x=-19.46, z=-29.95)
    s3d.join(plate, upper, lower)
    return plate
