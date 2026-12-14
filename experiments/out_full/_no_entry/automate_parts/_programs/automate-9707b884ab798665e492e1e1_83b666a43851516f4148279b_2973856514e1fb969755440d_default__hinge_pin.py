import math

import sand3d as s3d


def hinge_pin_alone():
    b0 = hinge_pin_body()
    return s3d.assembly("hinge_pin_alone", b0)


def hinge_pin_body():
    return s3d.group(
        "hinge_pin_body",
        s3d.transform(hinge_pin("hinge_pin"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0),
    )


def hinge_pin(name, diameter=3, length=29.9):
    pin = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90)
    s3d.chamfer(pin, 0.3, edges="top bottom", angle=45)
    return pin
