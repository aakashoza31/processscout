import math

import sand3d as s3d


def drive_shaft_alone():
    b0 = drive_shaft_body()
    return s3d.assembly("drive_shaft_alone", b0)


def drive_shaft_body():
    return s3d.group(
        "drive_shaft_body",
        s3d.transform(drive_shaft("drive_shaft"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def drive_shaft(name, length=58.53, diameter=6):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90)
    cutter = s3d.at(
        s3d.extrude("flat_tool", s3d.rect(diameter * 2, length * 0.36), diameter),
        y=-length * 0.32,
        z=diameter * 0.5 - 0.5,
    )
    s3d.cut(shaft, cutter)
    return shaft
