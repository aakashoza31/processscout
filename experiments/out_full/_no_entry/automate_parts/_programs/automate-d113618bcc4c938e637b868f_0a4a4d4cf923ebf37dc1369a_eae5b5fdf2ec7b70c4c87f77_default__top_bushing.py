import math

import sand3d as s3d


def top_bushing_alone():
    b0 = top_bushing_body()
    return s3d.assembly("top_bushing_alone", b0)


def top_bushing_body():
    return s3d.group(
        "top_bushing_body",
        s3d.transform(top_bushing("top_bushing"), x=0, y=0, z=7.28, rx=0, ry=0, rz=0),
    )


def top_bushing(name, outer_d=11.06, length=14.55, bore_d=5.94):
    body = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    s3d.hole(body, bore_d)
    return body
