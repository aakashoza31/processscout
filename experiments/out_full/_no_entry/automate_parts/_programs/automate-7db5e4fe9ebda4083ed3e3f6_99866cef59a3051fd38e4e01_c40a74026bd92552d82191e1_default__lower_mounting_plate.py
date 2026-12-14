import math

import sand3d as s3d


def lower_mounting_plate_alone():
    b0 = lower_mounting_plate_body()
    return s3d.assembly("lower_mounting_plate_alone", b0)


def lower_mounting_plate_body():
    return s3d.group(
        "lower_mounting_plate_body",
        s3d.transform(
            lower_mounting_plate("lower_mounting_plate"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0
        ),
    )


def lower_mounting_plate(name, width=50.8, thickness=3.18, height=101.6, bore_d=6.35):
    plate = s3d.extrude(name, s3d.rect(width, height, r=5.08), thickness, both=True)
    s3d.hole(plate, bore_d, on=(0, -44.45), depth=thickness)
    return s3d.at(plate, rx=90)
