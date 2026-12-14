import math

import sand3d as s3d


def pivot_arm_alone():
    b0 = pivot_arm_body()
    return s3d.assembly("pivot_arm_alone", b0)


def pivot_arm_body():
    return s3d.group(
        "pivot_arm_body",
        s3d.transform(pivot_arm("pivot_arm"), x=0, y=0, z=40.04, rx=0, ry=0, rz=0),
    )


def pivot_arm(name, length=179.07, thickness=4.32, height=80.08, bore_d=21.59):
    plate = s3d.at(s3d.extrude(name, s3d.rect(length, height), thickness, both=True), rx=90)
    frames = [
        s3d.Frame((73.69, 0, -24.19), normal=(0, 1, 0)),
        s3d.Frame((73.69, 0, 21.69), normal=(0, 1, 0)),
        s3d.Frame((-71.15, 0, 21.69), normal=(0, 1, 0)),
        s3d.Frame((-58.45, 0, -24.19), normal=(0, 1, 0)),
    ]
    s3d.hole(plate, bore_d, on=frames)
    return plate
