import math

import sand3d as s3d


def central_shaft_alone():
    b0 = central_shaft_body()
    return s3d.assembly("central_shaft_alone", b0)


def central_shaft_body():
    return s3d.group(
        "central_shaft_body",
        s3d.transform(central_shaft("central_shaft"), x=0, y=0, z=40, rx=0, ry=0, rz=0),
    )


def central_shaft(name, diameter=40, length=80, bore_d=6, bore_length=25):
    bevel_h = (diameter - (diameter - 6)) / 2
    shaft_h = length - bevel_h
    body = s3d.extrude(name, s3d.circle(diameter), shaft_h)
    bevel = s3d.at(s3d.cone(name + "_chamfer", diameter, bevel_h, d2=diameter - 6), z=shaft_h)
    s3d.join(body, bevel)
    s3d.hole(body, bore_d, depth=bore_length, on=body.face("bottom"))
    return s3d.at(body, z=-length / 2)
