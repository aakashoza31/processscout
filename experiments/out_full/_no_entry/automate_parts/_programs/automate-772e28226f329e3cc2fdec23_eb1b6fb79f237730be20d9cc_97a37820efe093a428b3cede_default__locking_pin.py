import math

import sand3d as s3d


def locking_pin_alone():
    b0 = locking_pin_body()
    return s3d.assembly("locking_pin_alone", b0)


def locking_pin_body():
    return s3d.group(
        "locking_pin_body",
        s3d.transform(locking_pin("locking_pin"), x=0, y=0, z=3.5, rx=0, ry=0, rz=0),
    )


def locking_pin(name, shaft_d=4, shaft_l=10, head_d=7, head_l=4):
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=2)
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_l, both=True), rx=90, y=-5)
    s3d.join(shaft, head)
    return shaft
