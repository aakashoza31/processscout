import math

import sand3d as s3d


def split_rim_alone():
    b0 = split_rim_body()
    return s3d.assembly("split_rim_alone", b0)


def split_rim_body():
    return s3d.group(
        "split_rim_body",
        s3d.transform(split_rim("split_rim"), x=0, y=0, z=50.25, rx=0, ry=0, rz=0),
    )


def split_rim(name, width=40.07, outer_d=100.5, small_bore=60.5, large_bore=80.5):
    half_w = width / 2
    outer_r = outer_d / 2
    small_r = small_bore / 2
    large_r = large_bore / 2
    inner_shoulder = 2.07
    inner_taper_length = 10
    outer_taper_length = 15
    x_inner_start = -half_w
    x_inner_step = x_inner_start + inner_shoulder
    x_large_start = x_inner_step + inner_taper_length
    x_outer_full = half_w - 25.07
    profile = [
        (small_r, x_inner_start),
        (small_r, x_inner_step),
        (large_r, x_large_start),
        (large_r, half_w),
        (outer_r, half_w),
        (outer_r, x_outer_full),
        (35.25, x_inner_start),
    ]
    ob = s3d.revolve(name, profile)
    return s3d.at(ob, ry=90)
