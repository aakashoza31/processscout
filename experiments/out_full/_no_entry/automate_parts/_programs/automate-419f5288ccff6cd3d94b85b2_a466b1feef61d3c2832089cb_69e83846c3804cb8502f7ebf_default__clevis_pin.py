import math

import sand3d as s3d


def clevis_pin_alone():
    b0 = clevis_pin_body()
    return s3d.assembly("clevis_pin_alone", b0)


def clevis_pin_body():
    return s3d.group(
        "clevis_pin_body",
        s3d.transform(clevis_pin("clevis_pin"), x=0, y=0, z=8.66, rx=0, ry=0, rz=0),
    )


def clevis_pin(name, shaft_d=12.7, shaft_l=55.88, head_d=16, head_l=4.07, bore_d=3.97):
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.at(shaft, rx=90, y=1.4)
    head = s3d.extrude("head", s3d.circle(head_d), head_l, both=True)
    head = s3d.at(head, rx=90, y=-28.575)
    tip = s3d.cone("tip", shaft_d, 2.54, d2=10.16)
    tip = s3d.at(tip, rx=-90, y=28.07)
    pin = s3d.join(shaft, head, tip)
    bore_frame = s3d.Frame((0, 26.24, 0), normal=(1, 0, 0))
    s3d.hole(pin, bore_d, on=bore_frame, depth=12.7)
    return pin
