import math

import sand3d as s3d


def m3_long_screw_alone():
    b0 = m3_long_screw_body()
    return s3d.assembly("m3_long_screw_alone", b0)


def m3_long_screw_body():
    return s3d.group(
        "m3_long_screw_body",
        s3d.transform(m3_long_screw("m3_long_screw"), x=0, y=0, z=14.75, rx=0, ry=0, rz=0),
    )


def m3_long_screw(
    name,
    shaft_d=3,
    shaft_l=25,
    head_d=5.5,
    head_l=4,
    mark_h=0.5,
    mark_size=3.5,
    mark_y=1.9,
    axis_x=0.03,
    axis_y=-0.48,
):
    height = shaft_l + head_l + mark_h
    shaft = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True),
        x=axis_x,
        y=axis_y,
        z=(shaft_l - height) / 2,
    )
    head = s3d.at(
        s3d.extrude("head", s3d.circle(head_d), head_l, both=True),
        x=axis_x,
        y=axis_y,
        z=height / 2 - mark_h - head_l / 2,
    )
    marking = raised_label("3-25", mark_size, mark_h, height / 2 - mark_h, mark_y)
    return s3d.join(shaft, head, marking)


def raised_label(label, size, height, z, y):
    return s3d.at(s3d.extrude("size_label", s3d.text(label, size), height), y=y, z=z)
