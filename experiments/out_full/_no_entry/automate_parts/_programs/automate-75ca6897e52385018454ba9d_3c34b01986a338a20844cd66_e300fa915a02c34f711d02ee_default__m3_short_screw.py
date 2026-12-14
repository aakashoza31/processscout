import math

import sand3d as s3d


def m3_short_screw_alone():
    b0 = m3_short_screw_body()
    return s3d.assembly("m3_short_screw_alone", b0)


def m3_short_screw_body():
    return s3d.group(
        "m3_short_screw_body",
        s3d.transform(m3_short_screw("m3_short_screw"), x=0, y=0, z=7.25, rx=0, ry=0, rz=0),
    )


def m3_short_screw(
    name,
    shaft_d=3,
    shaft_l=10,
    head_d=5.5,
    head_h=4,
    label_h=0.5,
    label_size=3.8,
    label_y=1.95,
    axis_x=-0.06,
    axis_y=-0.39,
):
    height = shaft_l + head_h + label_h
    shaft_z = (shaft_l - height) / 2
    head_z = shaft_z + (shaft_l + head_h) / 2
    shaft = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), x=axis_x, y=axis_y, z=shaft_z
    )
    head = s3d.at(
        s3d.extrude(name + "_head", s3d.circle(head_d), head_h, both=True),
        x=axis_x,
        y=axis_y,
        z=head_z,
    )
    marking = raised_label(name + "_label", "3-10", label_size, label_h)
    marking = s3d.at(marking, y=label_y, z=height / 2 - label_h)
    return s3d.join(shaft, head, marking)


def raised_label(name, label, size, height):
    return s3d.extrude(name, s3d.text(label, size), height)
