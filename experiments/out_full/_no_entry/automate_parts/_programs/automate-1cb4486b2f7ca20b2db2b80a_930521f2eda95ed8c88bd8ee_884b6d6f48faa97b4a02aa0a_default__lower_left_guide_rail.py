import math

import sand3d as s3d


def lower_left_guide_rail_alone():
    b0 = lower_left_guide_rail_body()
    return s3d.assembly("lower_left_guide_rail_alone", b0)


def lower_left_guide_rail_body():
    return s3d.group(
        "lower_left_guide_rail_body",
        s3d.transform(
            lower_left_guide_rail("lower_left_guide_rail"), x=0, y=0, z=6.5, rx=0, ry=0, rz=0
        ),
    )


def lower_left_guide_rail(name, length=600, width=13, height=13):
    half_w = width / 2
    half_h = height / 2
    inner = width / 2 - 4
    floor_z = -height / 2 + 3
    bevel_z = floor_z + width / 2 - inner
    profile = s3d.poly(
        [
            (-half_h, -half_w),
            (half_h, -half_w),
            (half_h, half_w),
            (-half_h + 1, half_w),
            (-bevel_z, inner),
            (-floor_z, inner),
            (-floor_z, -inner),
            (-bevel_z, -inner),
            (-half_h + 1, -half_w),
        ]
    )
    rail = s3d.extrude(name, profile, length, both=True)
    return s3d.at(rail, ry=90)
