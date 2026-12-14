import math

import sand3d as s3d


def cross_support_rail_alone():
    b0 = cross_support_rail_body()
    return s3d.assembly("cross_support_rail_alone", b0)


def cross_support_rail_body():
    return s3d.group(
        "cross_support_rail_body",
        s3d.transform(cross_support_rail("cross_support_rail"), x=0, y=0, z=44.5, rx=0, ry=0, rz=0),
    )


def cross_support_rail(name, length=900, depth=38, height=89, bore_d=20, bore_x=-350):
    rail = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    s3d.hole(rail, bore_d, on=s3d.local(rail, x=bore_x, y=0, z=0, rx=90))
    return rail
