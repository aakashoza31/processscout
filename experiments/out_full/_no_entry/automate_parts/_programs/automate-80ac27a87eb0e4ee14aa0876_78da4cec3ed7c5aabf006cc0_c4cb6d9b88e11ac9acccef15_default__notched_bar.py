import math

import sand3d as s3d


def notched_bar_alone():
    b0 = notched_bar_body()
    return s3d.assembly("notched_bar_alone", b0)


def notched_bar_body():
    return s3d.group(
        "notched_bar_body",
        s3d.transform(notched_bar("notched_bar"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def notched_bar(name, length=1500, width=200, thickness=25, left_step=100, notch_end=337, band=65):
    half_length = length / 2
    half_width = width / 2
    notch_start = -half_length + left_step
    notch_edge = -half_width + band
    outline = s3d.poly(
        [
            (-half_length, -half_width),
            (notch_start, -half_width),
            (notch_start, notch_edge),
            (notch_end, notch_edge),
            (notch_end, -half_width),
            (half_length, -half_width),
            (half_length, half_width),
            (-half_length, half_width),
        ]
    )
    return s3d.extrude(name, outline, thickness, both=True)
