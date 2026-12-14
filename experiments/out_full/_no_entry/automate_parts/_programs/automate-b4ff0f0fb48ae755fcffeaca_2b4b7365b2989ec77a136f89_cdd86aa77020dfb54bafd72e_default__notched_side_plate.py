import math

import sand3d as s3d


def notched_side_plate_alone():
    b0 = notched_side_plate_body()
    return s3d.assembly("notched_side_plate_alone", b0)


def notched_side_plate_body():
    return s3d.group(
        "notched_side_plate_body",
        s3d.transform(
            notched_side_plate("notched_side_plate"), x=0, y=0, z=609.6, rx=0, ry=0, rz=0
        ),
    )


def notched_side_plate(name, thickness=19.05, width=609.6, height=1219.2):
    half_w = width / 2
    half_h = height / 2
    notch_height = height / 3
    notch_back = width / 6
    upper_edge = -width / 3
    profile = s3d.poly(
        [
            (-half_h, upper_edge),
            (-half_h, half_w),
            (half_h, half_w),
            (half_h, -half_w),
            (notch_height, -half_w),
            (notch_height, notch_back),
            (0, notch_back),
            (0, upper_edge),
        ]
    )
    plate = s3d.extrude(name, profile, thickness, both=True)
    return s3d.at(plate, ry=90)
