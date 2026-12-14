import math

import sand3d as s3d


def crank_wheel_alone():
    b0 = crank_wheel_body()
    return s3d.assembly("crank_wheel_alone", b0)


def crank_wheel_body():
    return s3d.group(
        "crank_wheel_body",
        s3d.transform(crank_wheel("crank_wheel"), x=0, y=0, z=22.5, rx=0, ry=0, rz=0),
    )


def crank_wheel(name, d=45, depth=20, bore=8, center_bore=20, offset=16.25):
    wheel = s3d.extrude(name, s3d.circle(d), depth, both=True)
    wheel = s3d.at(wheel, rx=90)
    face = s3d.Frame((0, -depth / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(wheel, center_bore, on=face)
    s3d.hole(wheel, bore, on=[face.move(x=-offset), face.move(x=offset)])
    return wheel
