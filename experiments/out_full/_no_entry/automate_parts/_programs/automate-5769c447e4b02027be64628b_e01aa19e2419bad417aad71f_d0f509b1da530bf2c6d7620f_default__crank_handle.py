import math

import sand3d as s3d


def crank_handle_alone():
    b0 = crank_handle_body()
    return s3d.assembly("crank_handle_alone", b0)


def crank_handle_body():
    return s3d.group(
        "crank_handle_body",
        s3d.transform(crank_handle("crank_handle"), x=0, y=0, z=10.31, rx=0, ry=0, rz=0),
    )


def crank_handle(
    name, length=203.2, grip_d=19.05, shaft_d=12.19, shaft_length=176.28, pitch=190.5, fillet_r=1.52
):
    grip_length = length - pitch
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True), x=0.76, ry=90
    )
    grip = s3d.at(
        s3d.extrude("grip", s3d.circle(grip_d), grip_length, both=True), x=pitch / 2, ry=90
    )
    other = s3d.transform(s3d.copy(grip), mirror="x")
    s3d.join(shaft, grip, other)
    return shaft
