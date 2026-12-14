import math

import sand3d as s3d


def bottom_bushing_alone():
    b0 = bottom_bushing_body()
    return s3d.assembly("bottom_bushing_alone", b0)


def bottom_bushing_body():
    return s3d.group(
        "bottom_bushing_body",
        s3d.transform(bottom_bushing("bottom_bushing"), x=0, y=0, z=7.25, rx=0, ry=0, rz=0),
    )


def bottom_bushing(name, outer_d=11.06, bore_d=5.94, length=14.5):
    body = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    s3d.hole(body, bore_d)
    return body
