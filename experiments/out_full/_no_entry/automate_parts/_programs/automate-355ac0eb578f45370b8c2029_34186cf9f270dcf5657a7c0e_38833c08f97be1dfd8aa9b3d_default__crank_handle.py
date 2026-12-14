import math

import sand3d as s3d


def crank_handle_alone():
    b0 = crank_handle_body()
    return s3d.assembly("crank_handle_alone", b0)


def crank_handle_body():
    return s3d.group(
        "crank_handle_body",
        s3d.transform(crank_handle("crank_handle"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def crank_handle(name, d=20, length=30, bore_d=6.34, cross_d=5, cross_z=-5):
    body = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(body, bore_d)
    cross_bore(body, cross_d, cross_z)
    return body


def cross_bore(body, diameter, height):
    frame = s3d.Frame((0, 0, height), normal=(0, 1, 0))
    s3d.hole(body, diameter, on=frame)
