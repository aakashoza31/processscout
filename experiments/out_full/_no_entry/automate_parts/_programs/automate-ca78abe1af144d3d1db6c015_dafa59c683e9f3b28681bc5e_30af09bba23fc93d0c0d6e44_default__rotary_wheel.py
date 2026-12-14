import math

import sand3d as s3d


def rotary_wheel_alone():
    b0 = rotary_wheel_body()
    return s3d.assembly("rotary_wheel_alone", b0)


def rotary_wheel_body():
    return s3d.group(
        "rotary_wheel_body",
        s3d.transform(rotary_wheel("rotary_wheel"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def rotary_wheel(name, diameter=88.9, thickness=12.7, bore_d=7.94, groove_d=81.28, groove_r=3.97):
    wheel = grooved_rim(name, diameter / 2, thickness / 2, groove_d / 2, groove_r)
    s3d.hole(wheel, bore_d)
    return wheel


def grooved_rim(name, radius, half_height, groove_radius, round_r):
    profile = s3d.poly(
        [
            (0, -half_height),
            (radius, -half_height),
            (radius, -round_r),
            (groove_radius, -round_r),
            s3d.arc(center=(groove_radius, 0), r=round_r, start=270, end=90),
            (radius, round_r),
            (radius, half_height),
            (0, half_height),
        ]
    )
    return s3d.revolve(name, profile)
