import math

import sand3d as s3d


def support_plate_alone():
    b0 = support_plate_body()
    return s3d.assembly("support_plate_alone", b0)


def support_plate_body():
    return s3d.group(
        "support_plate_body",
        s3d.transform(support_plate("support_plate"), x=0, y=0, z=63.5, rx=0, ry=0, rz=0),
    )


def support_plate(name, width=19.05, length=76.2, height=127):
    plate = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    side_groove(plate, width, length)
    return plate


def side_groove(plate, width, length):
    groove_frame = s3d.Frame(
        origin=(-width / 2, 0, width + width / 2),
        normal=(-1, 0, 0),
        up=(0, 0, 1),
    )
    return s3d.pocket(plate, s3d.rect(length, width), depth=width / 2, on=groove_frame)
