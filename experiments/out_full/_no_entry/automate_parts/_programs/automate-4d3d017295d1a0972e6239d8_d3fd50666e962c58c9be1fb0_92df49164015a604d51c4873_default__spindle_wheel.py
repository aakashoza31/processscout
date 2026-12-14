import math

import sand3d as s3d


def spindle_wheel_alone():
    b0 = spindle_wheel_body()
    return s3d.assembly("spindle_wheel_alone", b0)


def spindle_wheel_body():
    return s3d.group(
        "spindle_wheel_body",
        s3d.transform(spindle_wheel("spindle_wheel"), x=0, y=0, z=19, rx=0, ry=0, rz=0),
    )


def spindle_wheel(name, flange_d=38, flange_l=1, stem_d=8, stem_l=16, wheel_d=18, wheel_l=20):
    flange = s3d.transform(s3d.extrude("flange", s3d.circle(flange_d), flange_l, both=True), rx=90)
    flange = s3d.transform(flange, y=-18)
    stem = s3d.transform(s3d.extrude("stem", s3d.circle(stem_d), stem_l, both=True), rx=90)
    stem = s3d.transform(stem, y=-9.5)
    wheel = s3d.transform(s3d.extrude("wheel", s3d.circle(wheel_d), wheel_l, both=True), rx=90)
    wheel = s3d.transform(wheel, y=8.5)
    return s3d.join(flange, stem, wheel)
