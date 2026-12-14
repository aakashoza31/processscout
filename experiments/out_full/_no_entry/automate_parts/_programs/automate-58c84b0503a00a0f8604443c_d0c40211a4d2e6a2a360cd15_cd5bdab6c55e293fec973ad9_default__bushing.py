import math

import sand3d as s3d


def bushing_alone():
    b0 = bushing_body()
    return s3d.assembly("bushing_alone", b0)


def bushing_body():
    return s3d.group(
        "bushing_body",
        s3d.transform(bushing("bushing"), x=0, y=0, z=11.12, rx=0, ry=0, rz=0),
    )


def bushing(name, length=25.4, flange_d=22.23, flange_l=3.17, body_d=15.88, bore_d=11.62):
    flange_x = length / 2 - flange_l / 2
    body_l = length - flange_l
    body_x = -length / 2 + body_l / 2
    flange = s3d.at(
        s3d.extrude("flange", s3d.circle(flange_d), flange_l, both=True), x=flange_x, ry=90
    )
    barrel = s3d.at(s3d.extrude("barrel", s3d.circle(body_d), body_l, both=True), x=body_x, ry=90)
    part = s3d.join(flange, barrel)
    s3d.hole(part, bore_d, depth=length, on=s3d.Frame((-length / 2, 0, 0), normal=(1, 0, 0)))
    return part
