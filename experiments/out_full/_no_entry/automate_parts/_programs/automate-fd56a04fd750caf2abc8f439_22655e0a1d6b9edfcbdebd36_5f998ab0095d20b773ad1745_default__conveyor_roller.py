import math

import sand3d as s3d


def conveyor_roller_alone():
    b0 = conveyor_roller_body()
    return s3d.assembly("conveyor_roller_alone", b0)


def conveyor_roller_body():
    return s3d.group(
        "conveyor_roller_body",
        s3d.transform(conveyor_roller("conveyor_roller"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def conveyor_roller(name, diameter=40, length=245, bore_diameter=37):
    outer = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90)
    inner = s3d.at(
        s3d.extrude("bore", s3d.circle(bore_diameter), length - 15, both=True), rx=90, y=2.5
    )
    roller = s3d.cut(outer, inner)
    slot = s3d.at(s3d.box("longitudinal_opening", 12, length - 15, 10), x=18, y=2.5)
    s3d.cut(roller, slot)
    return roller
