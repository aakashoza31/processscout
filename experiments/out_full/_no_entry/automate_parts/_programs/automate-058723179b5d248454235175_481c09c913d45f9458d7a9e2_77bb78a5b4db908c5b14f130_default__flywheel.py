import math

import sand3d as s3d


def flywheel_alone():
    b0 = flywheel_body()
    return s3d.assembly("flywheel_alone", b0)


def flywheel_body():
    return s3d.group(
        "flywheel_body",
        s3d.transform(flywheel("flywheel"), x=0, y=0, z=152.4, rx=0, ry=0, rz=0),
    )


def flywheel(name, diameter=304.8, thickness=50.8, bore_d=20, lower_bore_d=16, offset=100):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), rx=90)
    s3d.hole(wheel, bore_d, on=s3d.Frame((0, 0, 0), normal=(0, 1, 0)))
    s3d.hole(wheel, lower_bore_d, on=s3d.Frame((0, 0, -offset), normal=(0, 1, 0)))
    return wheel
