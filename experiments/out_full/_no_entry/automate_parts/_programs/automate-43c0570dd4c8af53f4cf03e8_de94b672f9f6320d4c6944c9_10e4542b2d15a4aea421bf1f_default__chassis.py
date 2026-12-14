import math

import sand3d as s3d


def chassis_alone():
    b0 = chassis_body()
    return s3d.assembly("chassis_alone", b0)


def chassis_body():
    return s3d.group(
        "chassis_body",
        s3d.transform(chassis("chassis"), x=0, y=0, z=13.71, rx=0, ry=0, rz=0),
    )


def chassis(name, width=61.36, depth=70.85, height=27.43, bore_d=19.05, floor=7.62, wall=9.1):
    outer = s3d.at(s3d.extrude(name, s3d.polygon(6, depth), height, both=True), rz=90)
    cavity = s3d.extrude("cavity", s3d.polygon(6, depth - 2 * wall), height - floor)
    cavity = s3d.at(cavity, z=-height / 2 + floor, rz=90)
    s3d.cut(outer, cavity)
    s3d.hole(outer, bore_d, on=s3d.Frame((0, 0, -0.42), normal=(1, 0, 0)))
    return outer
