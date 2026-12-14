import math

import sand3d as s3d


def bearing_688zz_alone():
    b0 = bearing_688zz_body()
    return s3d.assembly("bearing_688zz_alone", b0)


def bearing_688zz_body():
    return s3d.group(
        "bearing_688zz_body",
        s3d.transform(bearing_688zz("bearing_688zz"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def bearing_688zz(name, d=16, bore=8, h=5):
    outer = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(outer, bore)
    s3d.chamfer(outer, (d - 14.73) / 2, edges="top bottom", angle=45)
    return outer
