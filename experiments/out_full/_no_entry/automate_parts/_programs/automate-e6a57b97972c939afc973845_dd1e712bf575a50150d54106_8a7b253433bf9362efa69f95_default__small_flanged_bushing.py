import math

import sand3d as s3d


def small_flanged_bushing_alone():
    b0 = small_flanged_bushing_body()
    return s3d.assembly("small_flanged_bushing_alone", b0)


def small_flanged_bushing_body():
    return s3d.group(
        "small_flanged_bushing_body",
        s3d.transform(
            small_flanged_bushing("small_flanged_bushing"), x=0, y=0, z=10, rx=0, ry=0, rz=0
        ),
    )


def small_flanged_bushing(name, length=12, flange_d=20, bore_d=6, shaft_d=10):
    half = length / 2
    flange_length = 2
    chamfer_length = 1
    end_d = bore_d + 2 * chamfer_length
    flange_end = -half + flange_length
    shaft_end = half - chamfer_length
    profile = [
        (bore_d / 2, -half),
        (end_d / 2, -half),
        (bore_d / 2, -half + chamfer_length),
        (bore_d / 2, half),
        (shaft_d / 2 - chamfer_length, half),
        (shaft_d / 2, shaft_end),
        (shaft_d / 2, flange_end),
        (flange_d / 2, flange_end),
        (flange_d / 2, -half),
    ]
    return s3d.at(s3d.revolve(name, profile), ry=90)
