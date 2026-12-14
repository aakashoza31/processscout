import math

import sand3d as s3d


def inner_sleeve_alone():
    b0 = inner_sleeve_body()
    return s3d.assembly("inner_sleeve_alone", b0)


def inner_sleeve_body():
    return s3d.group(
        "inner_sleeve_body",
        s3d.transform(inner_sleeve("inner_sleeve"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def inner_sleeve(name, d=13.5, bore_d=8.5, h=5, chamfer_d=0.4):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(body, bore_d)
    s3d.chamfer(body, chamfer_d, edges="top bottom", angle=45)
    return body
