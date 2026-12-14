import math

import sand3d as s3d


def lead_chuck_alone():
    b0 = lead_chuck_body()
    return s3d.assembly("lead_chuck_alone", b0)


def lead_chuck_body():
    return s3d.group(
        "lead_chuck_body",
        s3d.transform(lead_chuck("lead_chuck"), x=0, y=0, z=11.7, rx=0, ry=0, rz=0),
    )


def lead_chuck(name, d=7.96, h=23.4):
    t = (d - 7.1) / 2
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(body, 7.1, depth=h - 9.5, on=s3d.local(body, z=4.74))
    s3d.fillet(body, 2, edges="bottom")
    return body
