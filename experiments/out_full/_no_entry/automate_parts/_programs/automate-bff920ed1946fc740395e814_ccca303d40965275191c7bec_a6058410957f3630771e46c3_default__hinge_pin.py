import math

import sand3d as s3d


def hinge_pin_alone():
    b0 = hinge_pin_body()
    return s3d.assembly("hinge_pin_alone", b0)


def hinge_pin_body():
    return s3d.group(
        "hinge_pin_body",
        s3d.transform(hinge_pin("hinge_pin"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def hinge_pin(name, length=100, diameter=10, bore_d=6.5):
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(diameter), length, both=True), ry=90, y=-0.22)
    s3d.hole(shaft, bore_d, on=s3d.grid(2, 1, 90).move(y=0))
    return shaft
