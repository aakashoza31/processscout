import math

import sand3d as s3d


def guide_bushing_alone():
    b0 = guide_bushing_body()
    return s3d.assembly("guide_bushing_alone", b0)


def guide_bushing_body():
    return s3d.group(
        "guide_bushing_body",
        s3d.transform(guide_bushing("guide_bushing"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def guide_bushing(name, width=40, depth=40, height=20, bore_d=15):
    corner = width * 0.1125
    body = s3d.extrude(name, s3d.rect(width, depth, chamfer=corner), height, both=True)
    s3d.hole(body, bore_d)
    return body
