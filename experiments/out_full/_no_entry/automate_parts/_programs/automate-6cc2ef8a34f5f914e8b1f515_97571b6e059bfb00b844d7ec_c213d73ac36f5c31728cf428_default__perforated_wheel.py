import math

import sand3d as s3d


def perforated_wheel_alone():
    b0 = perforated_wheel_body()
    return s3d.assembly("perforated_wheel_alone", b0)


def perforated_wheel_body():
    return s3d.group(
        "perforated_wheel_body",
        s3d.transform(perforated_wheel("perforated_wheel"), x=0, y=0, z=12, rx=0, ry=0, rz=0),
    )


def perforated_wheel(name, d=24, t=2, small_d=0.6, large_d=7, center_d=1.8):
    wheel = s3d.extrude(name, s3d.circle(d), t, both=True)
    small = [(-9.24, 4.06), (-4.06, -9.24), (9.24, -4.06), (4.06, 9.24)]
    large = [(2.15, -5.53), (5.53, 2.15), (-5.53, -2.15), (-2.15, 5.53)]
    s3d.hole(wheel, small_d, on=small)
    s3d.hole(wheel, large_d, on=large)
    s3d.hole(wheel, center_d, on=(0, 0))
    return s3d.at(wheel, rx=90)
