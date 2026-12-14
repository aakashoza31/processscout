import math

import sand3d as s3d


def pivot_cap_alone():
    b0 = pivot_cap_body()
    return s3d.assembly("pivot_cap_alone", b0)


def pivot_cap_body():
    return s3d.group(
        "pivot_cap_body",
        s3d.transform(pivot_cap("pivot_cap"), x=0, y=0, z=7.58, rx=0, ry=0, rz=0),
    )


def pivot_cap(name, diameter=14, length=10, shaft_d=9, bore_d=6):
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), length - 2, both=True)
    shaft = s3d.at(shaft, y=-1, rx=90)
    flange = s3d.extrude("flange", s3d.circle(diameter), 2, both=True)
    flange = s3d.at(flange, y=4, rx=90)
    s3d.fillet(flange, 2, edges="bottom")
    part = s3d.join(shaft, flange)
    s3d.hole(part, bore_d, on=s3d.Frame((0, -5, 0), normal=(0, -1, 0)), depth=5)
    return part
