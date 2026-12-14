import math

import sand3d as s3d


def crank_wheel_alone():
    b0 = crank_wheel_body()
    return s3d.assembly("crank_wheel_alone", b0)


def crank_wheel_body():
    return s3d.group(
        "crank_wheel_body",
        s3d.transform(crank_wheel("crank_wheel"), x=0, y=0, z=20.85, rx=0, ry=0, rz=0),
    )


def crank_wheel(name, diameter=41.7, thickness=5, small_d=3.82, large_d=5.58, offset=8.57):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), rx=90)
    s3d.hole(wheel, large_d, on=s3d.Frame((0, 0, 0), normal=(0, -1, 0)), depth=thickness)
    s3d.hole(wheel, small_d, on=s3d.Frame((0, 0, offset), normal=(0, -1, 0)), depth=thickness)
    return wheel
