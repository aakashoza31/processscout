import math

import sand3d as s3d


def upper_left_guide_rail_alone():
    b0 = upper_left_guide_rail_body()
    return s3d.assembly("upper_left_guide_rail_alone", b0)


def upper_left_guide_rail_body():
    return s3d.group(
        "upper_left_guide_rail_body",
        s3d.transform(
            upper_left_guide_rail("upper_left_guide_rail"), x=0, y=0, z=6.5, rx=0, ry=0, rz=0
        ),
    )


def upper_left_guide_rail(name, length=600, width=13, height=13):
    half_w = width / 2
    half_h = height / 2
    inner_half = half_w - 4
    foot_inner = half_w - 1
    inner_top = half_h - 3
    diagonal_bottom = -half_h + 3
    profile = s3d.poly(
        [
            (-half_w, half_h),
            (half_w, half_h),
            (half_w, -half_h),
            (foot_inner, -half_h),
            (inner_half, diagonal_bottom),
            (inner_half, inner_top),
            (-inner_half, inner_top),
            (-inner_half, diagonal_bottom),
            (-foot_inner, -half_h),
            (-half_w, -half_h),
        ]
    )
    rail = s3d.extrude(name, profile, length, both=True)
    return s3d.at(rail, ry=90)
