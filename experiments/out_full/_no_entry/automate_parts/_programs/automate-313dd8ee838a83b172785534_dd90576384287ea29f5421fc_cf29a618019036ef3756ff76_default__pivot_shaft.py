import math

import sand3d as s3d


def pivot_shaft_alone():
    b0 = pivot_shaft_body()
    return s3d.assembly("pivot_shaft_alone", b0)


def pivot_shaft_body():
    return s3d.group(
        "pivot_shaft_body",
        s3d.transform(pivot_shaft("pivot_shaft"), x=0, y=0, z=43.1, rx=0, ry=0, rz=0),
    )


def pivot_shaft(name, shaft_d=8, shaft_length=61.2, collar_d=15, collar_length=25):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_length, both=True), z=12.5)
    collar = s3d.at(s3d.extrude(name, s3d.circle(collar_d), collar_length, both=True), z=-30.6)
    s3d.join(shaft, collar)
    return shaft
