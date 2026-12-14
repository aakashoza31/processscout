import math

import sand3d as s3d


def hinge_pin_alone():
    b0 = hinge_pin_body()
    return s3d.assembly("hinge_pin_alone", b0)


def hinge_pin_body():
    return s3d.group(
        "hinge_pin_body",
        s3d.transform(hinge_pin("hinge_pin"), x=0, y=0, z=7.92, rx=0, ry=0, rz=0),
    )


def hinge_pin(name, shaft_length=63.5, shaft_d=6.35, head_d=15.85, head_length=4.75):
    shaft_center = 1.57
    head_center = -32.55
    head = s3d.at(
        s3d.extrude("head", s3d.circle(head_d), head_length, both=True), ry=90, x=head_center
    )
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True), ry=90, x=shaft_center
    )
    tip_length = 34.92 - (shaft_center + shaft_length / 2)
    tip = s3d.at(
        s3d.cone("tip", shaft_d, tip_length, d2=0), ry=90, x=shaft_center + shaft_length / 2
    )
    return s3d.join(head, shaft, tip)
