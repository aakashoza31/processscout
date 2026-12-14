import math

import sand3d as s3d


def hinge_pin_alone():
    b0 = hinge_pin_body()
    return s3d.assembly("hinge_pin_alone", b0)


def hinge_pin_body():
    return s3d.group(
        "hinge_pin_body",
        s3d.transform(hinge_pin("hinge_pin"), x=0, y=0, z=45.72, rx=0, ry=0, rz=0),
    )


def hinge_pin(name, shaft_d=5.94, shaft_l=88.65, head_d=11.06):
    tip_h = (shaft_d - 5.44) / 2
    head_h = 2.54
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), z=-1.14)
    tip = s3d.at(s3d.cone("tip", shaft_d, tip_h, d2=5.44), z=-45.72)
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_h, both=True), z=44.45)
    return s3d.join(shaft, tip, head)
