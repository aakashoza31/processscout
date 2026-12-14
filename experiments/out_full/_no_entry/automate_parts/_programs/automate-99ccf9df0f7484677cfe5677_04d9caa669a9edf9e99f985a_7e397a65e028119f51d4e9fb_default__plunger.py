import math

import sand3d as s3d


def plunger_alone():
    b0 = plunger_body()
    return s3d.assembly("plunger_alone", b0)


def plunger_body():
    return s3d.group(
        "plunger_body",
        s3d.transform(plunger("plunger"), x=0, y=0, z=55.5, rx=0, ry=0, rz=0),
    )


def plunger(name, length=111, body_d=16, flange_d=22.5, bore_d=6.8):
    bottom = -length / 2
    cone_top = bottom + 10
    flange_bottom = 2.5
    flange_top = 5.5
    top = length / 2
    profile = [
        (0, bottom),
        (4.5, bottom),
        (body_d / 2, cone_top),
        (body_d / 2, flange_bottom),
        (flange_d / 2, flange_bottom),
        (flange_d / 2, flange_top),
        (body_d / 2, flange_top),
        (body_d / 2, top),
        (0, top),
    ]
    part = s3d.revolve(name, profile)
    bore_len = 17.15
    bore_start = top - bore_len
    boring = s3d.at(s3d.cylinder("bore tool", bore_d, bore_len), z=bore_start + bore_len / 2)
    part = s3d.cut(part, boring)
    point = s3d.at(s3d.cone("drill point", bore_d, 3.9), z=bore_start - 3.9 / 2)
    return s3d.cut(part, point)
