import math

import sand3d as s3d


def clamp_pin_alone():
    b0 = clamp_pin_body()
    return s3d.assembly("clamp_pin_alone", b0)


def clamp_pin_body():
    return s3d.group(
        "clamp_pin_body",
        s3d.transform(clamp_pin("clamp_pin"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def clamp_pin(name, length=100, diameter=10, bore_diameter=7):
    pin = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), ry=90)
    holes = s3d.ring(
        2, length / 2 - diameter / 2, on=s3d.Frame((0, 0, 0), normal=(0, 1, 0), up=(0, 0, 1))
    )
    s3d.hole(pin, bore_diameter, on=holes)
    return pin
