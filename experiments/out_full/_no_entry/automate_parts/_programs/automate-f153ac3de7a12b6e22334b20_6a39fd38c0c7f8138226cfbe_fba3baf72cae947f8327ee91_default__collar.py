import math

import sand3d as s3d


def collar_alone():
    b0 = collar_body()
    return s3d.assembly("collar_alone", b0)


def collar_body():
    return s3d.group(
        "collar_body",
        s3d.transform(collar("collar"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def collar(name, d=80, bore_d=20, h=20):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(body, bore_d)
    s3d.fillet(body, 2, edges="top bottom")
    return body
