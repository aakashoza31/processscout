import math

import sand3d as s3d


def roller_support_plate_alone():
    b0 = roller_support_plate_body()
    return s3d.assembly("roller_support_plate_alone", b0)


def roller_support_plate_body():
    return s3d.group(
        "roller_support_plate_body",
        s3d.transform(
            roller_support_plate("roller_support_plate"), x=0, y=0, z=25, rx=0, ry=0, rz=0
        ),
    )


def roller_support_plate(name, thickness=4, width=30, height=50, bore_d=10):
    plate = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    bore_frame = s3d.Frame((0, 0, height * 0.3), normal=(1, 0, 0))
    plate = s3d.hole(plate, bore_d, depth=thickness, on=bore_frame)
    rebate = s3d.extrude("bottom_rebate", s3d.rect(thickness + 2, 2), 2, both=True)
    left = s3d.at(s3d.copy(rebate), y=-width / 2 + 1, z=-height / 2 + 1)
    right = s3d.at(rebate, y=width / 2 - 1, z=-height / 2 + 1)
    plate = s3d.cut(plate, left, right)
    return plate
