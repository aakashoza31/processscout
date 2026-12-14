import math

import sand3d as s3d


def bushing_alone():
    b0 = bushing_body()
    return s3d.assembly("bushing_alone", b0)


def bushing_body():
    return s3d.group(
        "bushing_body",
        s3d.transform(bushing("bushing"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def bushing(name, length=25.4, outer_d=19.05, bore_d=12.7):
    half = length / 2
    outer = outer_d / 2
    inner = bore_d / 2
    bevel = (outer_d - 17.53) / 2
    mouth = (14.22 - bore_d) / 2
    profile = [
        (inner + mouth, -half),
        (outer - bevel, -half),
        (outer, -half + bevel),
        (outer, half - bevel),
        (outer - bevel, half),
        (inner + mouth, half),
        (inner, half - mouth),
        (inner, -half + mouth),
    ]
    body = s3d.revolve(name, profile)
    body = s3d.at(body, rx=90)
    return body
