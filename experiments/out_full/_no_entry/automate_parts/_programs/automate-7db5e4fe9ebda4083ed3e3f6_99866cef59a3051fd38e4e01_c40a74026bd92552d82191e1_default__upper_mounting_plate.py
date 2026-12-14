import math

import sand3d as s3d


def upper_mounting_plate_alone():
    b0 = upper_mounting_plate_body()
    return s3d.assembly("upper_mounting_plate_alone", b0)


def upper_mounting_plate_body():
    return s3d.group(
        "upper_mounting_plate_body",
        s3d.transform(
            upper_mounting_plate("upper_mounting_plate"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0
        ),
    )


def upper_mounting_plate(name, width=50.8, thickness=3.175, height=101.6):
    plate = s3d.extrude(name, s3d.rect(width, height, r=5), thickness, both=True)
    s3d.hole(plate, 6.35, on=(0, height / 2 - 6.35))
    return s3d.at(plate, rx=90)
