import math

import sand3d as s3d


def saw_blade_alone():
    b0 = saw_blade_body()
    return s3d.assembly("saw_blade_alone", b0)


def saw_blade_body():
    return s3d.group(
        "saw_blade_body",
        s3d.transform(saw_blade("saw_blade"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def saw_blade(
    name, diameter=50.8, thickness=3.13, shaft_d=3.17, shaft_len=34.92, tip_d=1.27, tip_len=5.66
):
    plate = s3d.at(
        s3d.extrude(name, s3d.polygon(24, diameter), thickness, both=True), rx=90, y=-20.295
    )
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_len), rx=90, y=shaft_len / 2 - 1.27)
    tip = s3d.at(s3d.cylinder("tip", tip_d, tip_len), rx=90, y=shaft_len / 2 + tip_len)
    s3d.join(plate, shaft, tip)
    return plate
