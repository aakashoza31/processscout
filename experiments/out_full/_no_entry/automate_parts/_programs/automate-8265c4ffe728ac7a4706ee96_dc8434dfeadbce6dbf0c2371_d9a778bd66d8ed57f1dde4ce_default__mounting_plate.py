import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, width=100, thickness=10, height=50, shaft_d=6, shaft_l=5):
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(width, thickness / 2), height), z=-height / 2, y=thickness / 4
    )
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.at(shaft, y=-shaft_l / 2, rx=90)
    s3d.join(plate, shaft)
    return plate
