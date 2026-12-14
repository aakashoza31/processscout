import math

import sand3d as s3d


def sliding_plunger_alone():
    b0 = sliding_plunger_body()
    return s3d.assembly("sliding_plunger_alone", b0)


def sliding_plunger_body():
    return s3d.group(
        "sliding_plunger_body",
        s3d.transform(sliding_plunger("sliding_plunger"), x=0, y=0, z=3.74, rx=0, ry=0, rz=0),
    )


def sliding_plunger(name, length=23.39, shaft_d=5.69, collar_d=6.91):
    half = length / 2
    radius = shaft_d / 2
    collar_radius = collar_d / 2
    collar_length = 0.51
    shaft_length = 18.12
    shaft_center = 1.62
    shoulder = half - collar_length
    shaft_start = shaft_center - shaft_length / 2
    profile = [
        (0, -half),
        (radius * 0.64, -half),
        (radius * 0.78, -half + 0.8),
        (radius * 0.91, -half + 1.8),
        (radius, shaft_start),
        (radius, shoulder),
        (collar_radius, shoulder),
        (collar_radius, half),
        (0, half),
    ]
    ob = s3d.revolve(name, profile)
    return s3d.at(ob, ry=90)
