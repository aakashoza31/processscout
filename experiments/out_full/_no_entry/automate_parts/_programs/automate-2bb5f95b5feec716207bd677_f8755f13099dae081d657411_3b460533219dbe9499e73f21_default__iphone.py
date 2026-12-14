import math

import sand3d as s3d


def iphone_alone():
    b0 = iphone_body()
    return s3d.assembly("iphone_alone", b0)


def iphone_body():
    return s3d.group(
        "iphone_body",
        s3d.transform(iphone("iphone"), x=0, y=0, z=4.01, rx=0, ry=0, rz=0),
    )


def iphone(name, w=70.02, h=141.67, t=8.02):
    body = s3d.extrude(name, s3d.rect(w, h, r=9), t, both=True)
    s3d.fillet(body, 1.5, edges="top bottom")
    camera_recess(body, 15, h / 2 - 16, t)
    detail_holes(body, h)
    return body


def camera_recess(body, d, y, t):
    s3d.hole(body, d, on=s3d.local(body, 0, y, t / 2), depth=0.3)


def detail_holes(body, h):
    s3d.hole(body, 3.5, on=s3d.local(body, -22, -62.5, 0.5), depth=15)
    s3d.hole(body, 1, on=s3d.local(body, 0, -h / 2 + 8, 4), depth=0.5)
