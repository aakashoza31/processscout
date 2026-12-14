import math

import sand3d as s3d


def v_wheel_alone():
    b0 = v_wheel_body()
    return s3d.assembly("v_wheel_alone", b0)


def v_wheel_body():
    return s3d.group(
        "v_wheel_body",
        s3d.transform(v_wheel("v_wheel"), x=0, y=0, z=1.95, rx=0, ry=0, rz=0),
    )


def v_wheel(name, bore_d=9.5, outer_d=13.4, thickness=3.9, cone_d=10.5, pitch=2.45):
    inner = bore_d / 2
    small = cone_d / 2
    large = outer_d / 2
    half = thickness / 2
    profile = [
        (inner, -half),
        (small, -half),
        (large, -half + (large - small)),
        (large, half - (large - small)),
        (small, half),
        (inner, half),
    ]
    return s3d.revolve(name, profile)
