import math

import sand3d as s3d


def bottom_cap_alone():
    b0 = bottom_cap_body()
    return s3d.assembly("bottom_cap_alone", b0)


def bottom_cap_body():
    return s3d.group(
        "bottom_cap_body",
        s3d.transform(bottom_cap("bottom_cap"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0),
    )


def bottom_cap(name, outer_d=18, thickness=3, bore_d=5):
    radius = outer_d / 2
    inner = bore_d / 2
    bevel_height = (outer_d - 14) / 2
    profile = [
        (inner, -thickness / 2),
        (radius - bevel_height, -thickness / 2),
        (radius, -thickness / 2 + bevel_height),
        (radius, thickness / 2),
        (inner, thickness / 2),
    ]
    return s3d.revolve(name, profile)
