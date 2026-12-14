import math

import sand3d as s3d


def hinge_pin_alone():
    b0 = hinge_pin_body()
    return s3d.assembly("hinge_pin_alone", b0)


def hinge_pin_body():
    return s3d.group(
        "hinge_pin_body",
        s3d.transform(hinge_pin("hinge_pin"), x=0, y=0, z=22.19, rx=0, ry=0, rz=0),
    )


def hinge_pin(name, shaft_d=24.5, shaft_l=290, flange_d=41, flange_t=8):
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=-3)
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True), rx=90, y=146)
    s3d.join(shaft, flange)
    return shaft
