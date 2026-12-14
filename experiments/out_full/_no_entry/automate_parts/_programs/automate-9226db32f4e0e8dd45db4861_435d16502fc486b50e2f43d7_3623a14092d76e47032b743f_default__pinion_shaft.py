import math

import sand3d as s3d


def pinion_shaft_alone():
    b0 = pinion_shaft_body()
    return s3d.assembly("pinion_shaft_alone", b0)


def pinion_shaft_body():
    return s3d.group(
        "pinion_shaft_body",
        s3d.transform(pinion_shaft("pinion_shaft"), x=0, y=0, z=15.88, rx=0, ry=0, rz=0),
    )


def pinion_shaft(name, bore_d=12.7, large_d=31.75, middle_d=19.05, tip_d=12.7):
    large_len = 46.1
    middle_len = 55.63
    tip_len = 23.88
    chamfer_len = 1.525
    large = s3d.at(s3d.extrude(name, s3d.circle(large_d), large_len, both=True), rx=90, y=-40.51)
    middle = s3d.at(s3d.extrude(name, s3d.circle(middle_d), middle_len, both=True), rx=90, y=10.35)
    tip = s3d.at(s3d.extrude(name, s3d.circle(tip_d), tip_len, both=True), rx=90, y=51.63)
    low_chamfer = s3d.at(s3d.cone(name, large_d, chamfer_len, d2=28.7), rx=90, y=-63.56)
    high_chamfer = s3d.at(s3d.cone(name, tip_d, chamfer_len, d2=9.65), rx=90, y=63.57)
    result = s3d.join(large, middle, tip, low_chamfer, high_chamfer)
    s3d.hole(result, bore_d, on=s3d.Frame((0, -52.39, 0), normal=(1, 0, 0)), depth=31.75)
    return result
