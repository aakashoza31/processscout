import math

import sand3d as s3d


def upper_right_guide_rail_alone():
    b0 = upper_right_guide_rail_body()
    return s3d.assembly("upper_right_guide_rail_alone", b0)


def upper_right_guide_rail_body():
    return s3d.group(
        "upper_right_guide_rail_body",
        s3d.transform(
            upper_right_guide_rail("upper_right_guide_rail"), x=0, y=0, z=6.5, rx=0, ry=0, rz=0
        ),
    )


def upper_right_guide_rail(name, length=600, width=13, height=13):
    half_width = width / 2
    half_height = height / 2
    opening_half = 2.5
    shoulder_z = 3.5
    profile = s3d.poly(
        [
            (-half_width, half_height),
            (half_width, half_height),
            (half_width, -half_height),
            (opening_half, -half_height),
            (opening_half, shoulder_z),
            (-opening_half, shoulder_z),
            (-opening_half, -half_height),
            (-half_width, -half_height),
        ]
    )
    rail = s3d.extrude(
        name, profile, length, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    )
    return rail
