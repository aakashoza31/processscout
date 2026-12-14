import math

import sand3d as s3d


def idler_wheel_alone():
    b0 = idler_wheel_body()
    return s3d.assembly("idler_wheel_alone", b0)


def idler_wheel_body():
    return s3d.group(
        "idler_wheel_body",
        s3d.transform(idler_wheel("idler_wheel"), x=0, y=0, z=7.04, rx=0, ry=0, rz=0),
    )


def idler_wheel(name, diameter=13, width=4.03, bore_d=4):
    radius = diameter / 2
    half = width / 2
    tread = radius - 1.15
    inset = 0.1
    profile = [
        (bore_d / 2, -half),
        (4.45, -half),
        (4.55, -half + inset),
        (4.65, -half),
        (5.9, -half),
        (6.0, -half + inset),
        (radius, -half + inset),
        (radius, -half + 0.42),
        (radius - 0.45, -half + 0.62),
        (tread, -0.75),
        (tread, 0.75),
        (radius - 0.45, half - 0.62),
        (radius, half - 0.42),
        (radius, half - inset),
        (6.0, half),
        (5.9, half),
        (4.65, half),
        (4.55, half - inset),
        (4.45, half),
        (bore_d / 2, half),
    ]
    wheel = s3d.revolve(name, profile)
    return s3d.at(wheel, rx=90)
