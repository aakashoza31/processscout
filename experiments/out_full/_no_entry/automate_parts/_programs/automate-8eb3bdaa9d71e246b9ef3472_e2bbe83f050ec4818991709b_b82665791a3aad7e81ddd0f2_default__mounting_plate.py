import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=31.75, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name,
    width=63.5,
    depth=31.75,
    height=63.5,
    plate_t=6.35,
    recess_d=52.32,
    shaft_d=9.53,
    bore_d=6.35,
    mount_d=2.71,
    cross_d=2.26,
    cross_z=24.89,
):
    back = -depth / 2
    front = back + plate_t
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, height), plate_t), y=front, rx=90)
    plate = back_recess(plate, recess_d, plate_t / 2, back)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), depth - plate_t), y=front, rx=-90)
    plate = s3d.join(plate, shaft)
    plate = s3d.hole(plate, bore_d, on=s3d.Frame((0, depth / 2, 0), (0, 1, 0)))
    plate = mounting_holes(
        plate,
        mount_d,
        width / 2 - plate_t / 2,
        height / 2 - plate_t / 2,
        height / 2 - plate_t * 2,
        front,
    )
    plate = s3d.hole(
        plate,
        cross_d,
        depth=depth / 2,
        on=s3d.Frame((width / 2, back + plate_t / 4, cross_z), (1, 0, 0)),
    )
    return plate


def back_recess(plate, diameter, depth, back):
    return s3d.pocket(
        plate, s3d.circle(diameter), depth=depth, on=s3d.Frame((0, back, 0), (0, -1, 0))
    )


def mounting_holes(plate, diameter, x_pitch, left_pitch, right_pitch, front):
    left = s3d.Frame((-x_pitch, front, 0), (0, 1, 0), (0, 0, 1))
    right = s3d.Frame((x_pitch, front, 0), (0, 1, 0), (0, 0, 1))
    plate = s3d.hole(plate, diameter, on=s3d.grid(1, 2, py=left_pitch * 2, on=left))
    return s3d.hole(plate, diameter, on=s3d.grid(1, 2, py=right_pitch * 2, on=right))
