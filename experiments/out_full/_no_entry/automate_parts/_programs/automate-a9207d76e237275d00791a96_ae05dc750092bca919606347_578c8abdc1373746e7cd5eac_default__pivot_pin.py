import math

import sand3d as s3d


def pivot_pin_alone():
    b0 = pivot_pin_body()
    return s3d.assembly("pivot_pin_alone", b0)


def pivot_pin_body():
    return s3d.group(
        "pivot_pin_body",
        s3d.transform(pivot_pin("pivot_pin"), x=0, y=0, z=2.9, rx=0, ry=0, rz=0),
    )


def pivot_pin(name, diameter=5.8, length=18, tip_diameter=3.8):
    tip_length = (diameter - tip_diameter) / 2
    shaft_length = length - tip_length
    shaft = s3d.extrude(name, s3d.circle(diameter), shaft_length, both=True)
    shaft = s3d.at(shaft, rx=90, y=-tip_length / 2)
    tip = s3d.cone(name, diameter, tip_length, d2=tip_diameter)
    tip = s3d.at(tip, rx=-90, y=(length - tip_length) / 2 - tip_length / 2)
    return s3d.join(shaft, tip)
