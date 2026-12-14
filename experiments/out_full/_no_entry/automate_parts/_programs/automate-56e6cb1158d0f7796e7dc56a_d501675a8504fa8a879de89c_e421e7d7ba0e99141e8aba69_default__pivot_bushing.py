import math

import sand3d as s3d


def pivot_bushing_alone():
    b0 = pivot_bushing_body()
    return s3d.assembly("pivot_bushing_alone", b0)


def pivot_bushing_body():
    return s3d.group(
        "pivot_bushing_body",
        s3d.transform(pivot_bushing("pivot_bushing"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def pivot_bushing(name, d=21.18, h=12.7, bore_d=17.2, bore_h=10.16):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(body, bore_d, depth=bore_h, on=s3d.local(body, z=h / 2))
    return body
