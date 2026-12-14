import math

import sand3d as s3d


def wheel_plate_alone():
    b0 = wheel_plate_body()
    return s3d.assembly("wheel_plate_alone", b0)


def wheel_plate_body():
    return s3d.group(
        "wheel_plate_body",
        s3d.transform(wheel_plate("wheel_plate"), x=0, y=0, z=246.25, rx=0, ry=0, rz=0),
    )


def wheel_plate(name, diameter=455, thickness=15, bore_d=75, small_d=8):
    plate = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), rx=90, y=3.6)
    face = s3d.Frame((0, -3.9, 0), normal=(0, 1, 0))
    s3d.hole(plate, bore_d, on=face)
    frames = s3d.grid(2, 2, 130, 18, on=face)
    s3d.hole(plate, small_d, on=frames)
    return plate
