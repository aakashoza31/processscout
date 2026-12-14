import math

import sand3d as s3d


def pole_alone():
    b0 = pole_body()
    return s3d.assembly("pole_alone", b0)


def pole_body():
    return s3d.group(
        "pole_body",
        s3d.transform(pole("pole"), x=0, y=0, z=1295.4, rx=0, ry=0, rz=0),
    )


def pole(name, d=21.34, length=2590.8, bore_d=15.8):
    shaft = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(shaft, bore_d, depth=length)
    return shaft
