import math

import sand3d as s3d


def hinge_pin_alone():
    b0 = hinge_pin_body()
    return s3d.assembly("hinge_pin_alone", b0)


def hinge_pin_body():
    return s3d.group(
        "hinge_pin_body",
        s3d.transform(hinge_pin("hinge_pin"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def hinge_pin(name, width=10, length=30, height=35):
    shaft_d = width
    foot_h = height - 25
    foot_length = length - shaft_d + shaft_d / 2
    foot = s3d.at(
        s3d.extrude("foot", s3d.rect(width, foot_length), foot_h, both=True),
        y=length / 2 - foot_length / 2,
        z=-height / 2 + foot_h / 2,
    )
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), height, both=True), y=-length / 2 + shaft_d / 2
    )
    return s3d.join(foot, shaft)
