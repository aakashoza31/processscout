import math

import sand3d as s3d


def pivot_shaft_alone():
    b0 = pivot_shaft_body()
    return s3d.assembly("pivot_shaft_alone", b0)


def pivot_shaft_body():
    return s3d.group(
        "pivot_shaft_body",
        s3d.transform(pivot_shaft("pivot_shaft"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def pivot_shaft(name, shaft_d=5, collar_d=8, length=16, collar_t=1, collar_y=2.5):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), length, both=True), rx=90)
    collar = shaft_collar(collar_d, collar_t, collar_y)
    return s3d.join(shaft, collar)


def shaft_collar(diameter, thickness, y):
    return s3d.at(s3d.extrude("collar", s3d.circle(diameter), thickness, both=True), y=y, rx=90)
