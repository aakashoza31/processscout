import math

import sand3d as s3d


def lower_right_guide_rail_alone():
    b0 = lower_right_guide_rail_body()
    return s3d.assembly("lower_right_guide_rail_alone", b0)


def lower_right_guide_rail_body():
    return s3d.group(
        "lower_right_guide_rail_body",
        s3d.transform(
            lower_right_guide_rail("lower_right_guide_rail"), x=0, y=0, z=6.5, rx=0, ry=0, rz=0
        ),
    )


def lower_right_guide_rail(name, length=600, width=13, height=13):
    half_w = width / 2
    half_h = height / 2
    groove_half = 2.5
    floor_z = -3.5
    shoulder_z = 2.5
    profile = s3d.poly(
        [
            (half_h, -half_w),
            (-half_h, -half_w),
            (-half_h, half_w),
            (-shoulder_z, groove_half),
            (-floor_z, groove_half),
            (-floor_z, -groove_half),
            (-shoulder_z, -groove_half),
            (-half_h, -half_w),
        ]
    )
    rail = s3d.extrude(name, profile, length, both=True)
    return s3d.at(rail, ry=90)
