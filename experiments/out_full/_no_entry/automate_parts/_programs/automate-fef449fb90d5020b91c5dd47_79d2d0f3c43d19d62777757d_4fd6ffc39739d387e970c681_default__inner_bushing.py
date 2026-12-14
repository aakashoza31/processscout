import math

import sand3d as s3d


def inner_bushing_alone():
    b0 = inner_bushing_body()
    return s3d.assembly("inner_bushing_alone", b0)


def inner_bushing_body():
    return s3d.group(
        "inner_bushing_body",
        s3d.transform(inner_bushing("inner_bushing"), x=0, y=0, z=13, rx=0, ry=0, rz=0),
    )


def inner_bushing(name, length=14, outer_d=26, bore_d=20):
    body = s3d.tube(name, outer_d, bore_d, length)
    body = s3d.at(body, z=-length / 2)
    return s3d.transform(body, ry=90)
