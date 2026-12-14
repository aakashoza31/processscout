import math

import sand3d as s3d


def cover_plate_alone():
    b0 = cover_plate_body()
    return s3d.assembly("cover_plate_alone", b0)


def cover_plate_body():
    return s3d.group(
        "cover_plate_body",
        s3d.transform(cover_plate("cover_plate"), x=0, y=0, z=31.75, rx=0, ry=0, rz=0),
    )


def cover_plate(
    name,
    thickness=12.7,
    width=44.45,
    height=63.5,
    hole_d=4.76,
    counterbore_d=9.53,
    hole_pitch_y=31.75,
    hole_pitch_z=50.8,
    relief_width=19.05,
    relief_floor=3.12,
):
    plate = s3d.extrude(name, s3d.rect(height, width, r=thickness / 2), thickness, both=True)
    drill_pattern(plate, hole_d, counterbore_d, thickness / 2, hole_pitch_z, hole_pitch_y)
    plate = s3d.transform(plate, ry=90)
    face_relief(plate, height, relief_width, thickness / 2 - relief_floor)
    return plate


def drill_pattern(plate, diameter, counterbore_d, depth, pitch_long, pitch_short):
    s3d.hole(
        plate,
        diameter,
        cbore=(counterbore_d, depth),
        on=s3d.grid(2, 2, pitch_long, pitch_short, on=plate.face("bottom")),
    )


def face_relief(plate, height, width, depth):
    s3d.pocket(plate, s3d.rect(width, height), depth=depth, on=s3d.bbox(plate, "+X"))
