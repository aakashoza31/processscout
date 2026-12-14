import math

import sand3d as s3d


def support_plate_alone():
    b0 = support_plate_body()
    return s3d.assembly("support_plate_alone", b0)


def support_plate_body():
    return s3d.group(
        "support_plate_body",
        s3d.transform(support_plate("support_plate"), x=0, y=0, z=21.23, rx=0, ry=0, rz=0),
    )


def support_plate(name, length=200, width=127, height=42.45):
    half_w = width / 2
    half_h = height / 2
    profile = s3d.poly([(half_h, -half_w), (-half_h, half_w), (half_h, half_w)])
    plate = s3d.extrude(name, profile, length, both=True)
    plate = s3d.at(plate, ry=90)
    return plate
