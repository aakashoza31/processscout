import math

import sand3d as s3d


def adjustment_bar_alone():
    b0 = adjustment_bar_body()
    return s3d.assembly("adjustment_bar_alone", b0)


def adjustment_bar_body():
    return s3d.group(
        "adjustment_bar_body",
        s3d.transform(adjustment_bar("adjustment_bar"), x=0, y=0, z=7, rx=0, ry=0, rz=0),
    )


def adjustment_bar(name, length=70, width=25, thickness=14, bore_d=9, relief_depth=2):
    bar = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    rib_width = length / 5
    rib_x = -rib_width
    bar = drill_adjuster(bar, bore_d, rib_x)
    bar = relieve_bottom(bar, length, width, thickness, rib_width, rib_x, relief_depth)
    return bar


def drill_adjuster(bar, diameter, x):
    return s3d.hole(bar, diameter, on=(x, 0))


def relieve_bottom(bar, length, width, thickness, rib_width, rib_x, depth):
    left_width = length / 2 + rib_x - rib_width / 2
    right_width = length / 2 - rib_x - rib_width / 2
    left = s3d.at(
        s3d.box("left_relief", left_width, width, depth),
        x=-length / 2 + left_width / 2,
        z=-thickness / 2,
    )
    right = s3d.at(
        s3d.box("right_relief", right_width, width, depth),
        x=length / 2 - right_width / 2,
        z=-thickness / 2,
    )
    return s3d.cut(bar, left, right)
