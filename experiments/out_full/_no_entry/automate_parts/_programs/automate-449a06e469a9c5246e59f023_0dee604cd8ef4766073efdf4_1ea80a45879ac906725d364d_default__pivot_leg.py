import math

import sand3d as s3d


def pivot_leg_alone():
    b0 = pivot_leg_body()
    return s3d.assembly("pivot_leg_alone", b0)


def pivot_leg_body():
    return s3d.group(
        "pivot_leg_body",
        s3d.transform(pivot_leg("pivot_leg"), x=0, y=0, z=44.5, rx=0, ry=0, rz=0),
    )


def pivot_leg(name, length=900, thickness=38, height=89):
    leg = s3d.extrude(name, s3d.rect(length, thickness), height, both=True)
    s3d.hole(leg, 20, on=s3d.local(leg, x=-350, y=0, z=0, rx=90))
    s3d.hole(leg, 1, on=s3d.local(leg, x=0, y=0, z=0, rx=90))
    return leg
