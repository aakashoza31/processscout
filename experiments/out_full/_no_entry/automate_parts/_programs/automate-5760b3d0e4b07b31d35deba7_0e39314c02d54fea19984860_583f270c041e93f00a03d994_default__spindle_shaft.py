import math

import sand3d as s3d


def spindle_shaft_alone():
    b0 = spindle_shaft_body()
    return s3d.assembly("spindle_shaft_alone", b0)


def spindle_shaft_body():
    return s3d.group(
        "spindle_shaft_body",
        s3d.transform(spindle_shaft("spindle_shaft"), x=0, y=0, z=5.14, rx=0, ry=0, rz=0),
    )


def spindle_shaft(name, length=149.8, diameter=9.5):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90, y=-0.1)
    return s3d.fillet(shaft, 0.2, edges="top bottom")
