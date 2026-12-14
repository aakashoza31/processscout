import math

import sand3d as s3d


def support_leg_alone():
    b0 = support_leg_body()
    return s3d.assembly("support_leg_alone", b0)


def support_leg_body():
    return s3d.group(
        "support_leg_body",
        s3d.transform(support_leg("support_leg"), x=0, y=0, z=625, rx=0, ry=0, rz=0),
    )


def support_leg(name, w=38.1, d=88.9, h=1250):
    leg = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    bore(leg, w, d, h)
    return leg


def bore(leg, w, d, h):
    s3d.hole(leg, 10, on=s3d.local(leg, z=h * 0 + 275, ry=90))
