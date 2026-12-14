import math

import sand3d as s3d


def cutting_wheel_alone():
    b0 = cutting_wheel_body()
    return s3d.assembly("cutting_wheel_alone", b0)


def cutting_wheel_body():
    return s3d.group(
        "cutting_wheel_body",
        s3d.transform(cutting_wheel("cutting_wheel"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def cutting_wheel(name, w=130, thickness=5, h=100, small_d=5, large_d=10):
    wheel = s3d.extrude(name, s3d.ellipse(w, h), thickness, both=True)
    s3d.hole(wheel, small_d, on=(-13.11, 25.61))
    s3d.hole(wheel, large_d, on=(35, 0))
    return s3d.at(wheel, rx=90)
