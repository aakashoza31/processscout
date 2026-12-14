import math

import sand3d as s3d


def crosshead_alone():
    b0 = crosshead_body()
    return s3d.assembly("crosshead_alone", b0)


def crosshead_body():
    return s3d.group(
        "crosshead_body",
        s3d.transform(crosshead("crosshead"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def crosshead(name, length=215.9, depth=23.81, height=19.05):
    half = length / 2
    hole_x = 95.25
    notch_center = -31.75
    notch_half = 12.7
    notch_depth = 12.7
    left_notch = notch_center - notch_half
    right_notch = notch_center + notch_half
    profile = s3d.poly(
        [
            (-half, -height / 2),
            (half, -height / 2),
            (half, height / 2),
            (right_notch, height / 2),
            (notch_center, height / 2 - notch_depth),
            (left_notch, height / 2),
            (-half, height / 2),
        ]
    )
    bar = s3d.extrude(name, profile, depth, both=True)
    s3d.hole(bar, 6.35, on=s3d.grid(2, 1, hole_x * 2))
    return s3d.at(bar, rx=90)
