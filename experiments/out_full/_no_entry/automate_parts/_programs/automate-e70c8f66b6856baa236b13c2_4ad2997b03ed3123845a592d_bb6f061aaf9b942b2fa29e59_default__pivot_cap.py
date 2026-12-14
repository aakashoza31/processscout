import math

import sand3d as s3d


def pivot_cap_alone():
    b0 = pivot_cap_body()
    return s3d.assembly("pivot_cap_alone", b0)


def pivot_cap_body():
    return s3d.group(
        "pivot_cap_body",
        s3d.transform(pivot_cap("pivot_cap"), x=0, y=0, z=33.3, rx=0, ry=0, rz=0),
    )


def pivot_cap(name, d=179.8, h=66.6, top_d=136):
    radius = d / 2
    half_h = h / 2
    top_r = top_d / 2
    profile = [
        (0, -half_h),
        (top_r, -half_h),
        (top_r + (radius - top_r) * 0.58, -half_h * 0.65),
        (radius, 0),
        (top_r + (radius - top_r) * 0.58, half_h * 0.65),
        (top_r, half_h),
        (0, half_h),
    ]
    return s3d.revolve(name, profile)
