import math

import sand3d as s3d


def nut_alone():
    b0 = nut_body()
    return s3d.assembly("nut_alone", b0)


def nut_body():
    return s3d.group(
        "nut_body",
        s3d.transform(nut("nut"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def nut(name, w=10, d=11.55, h=5, bore_d=8):
    body = s3d.extrude(name, s3d.polygon(6, d), h)
    s3d.at(body, rz=90, z=-h / 2)
    s3d.hole(body, bore_d)
    return body
