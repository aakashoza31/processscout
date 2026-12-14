import math

import sand3d as s3d


def hinge_pin_alone():
    b0 = hinge_pin_body()
    return s3d.assembly("hinge_pin_alone", b0)


def hinge_pin_body():
    return s3d.group(
        "hinge_pin_body",
        s3d.transform(hinge_pin("hinge_pin"), x=0, y=0, z=17.78, rx=0, ry=0, rz=0),
    )


def hinge_pin(name, shaft_d=2.26, shaft_l=30.48, collar_d=3.81, collar_l=5.08):
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), z=2.54)
    collar = s3d.at(s3d.extrude("collar", s3d.circle(collar_d), collar_l, both=True), z=-15.24)
    return s3d.join(shaft, collar)
