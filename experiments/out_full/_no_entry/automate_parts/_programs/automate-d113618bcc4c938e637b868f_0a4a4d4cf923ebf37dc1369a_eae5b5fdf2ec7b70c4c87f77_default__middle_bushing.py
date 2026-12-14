import math

import sand3d as s3d


def middle_bushing_alone():
    b0 = middle_bushing_body()
    return s3d.assembly("middle_bushing_alone", b0)


def middle_bushing_body():
    return s3d.group(
        "middle_bushing_body",
        s3d.transform(middle_bushing("middle_bushing"), x=0, y=0, z=9.15, rx=0, ry=0, rz=0),
    )


def middle_bushing(name, outer_d=11.06, bore_d=5.94, length=18.31):
    body = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    s3d.hole(body, bore_d)
    return body
