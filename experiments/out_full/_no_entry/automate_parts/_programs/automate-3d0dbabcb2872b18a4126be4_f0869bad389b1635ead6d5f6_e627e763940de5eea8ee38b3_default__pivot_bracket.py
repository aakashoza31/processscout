import math

import sand3d as s3d


def pivot_bracket_alone():
    b0 = pivot_bracket_body()
    return s3d.assembly("pivot_bracket_alone", b0)


def pivot_bracket_body():
    return s3d.group(
        "pivot_bracket_body",
        s3d.transform(pivot_bracket("pivot_bracket"), x=0, y=0, z=12, rx=0, ry=0, rz=0),
    )


def pivot_bracket(name, width=26, thickness=6.35, height=24, bore_d=3):
    x_left = -width / 2
    x_inner = -8
    x_right_inner = 7
    x_right = width / 2
    z_bottom = -height / 2
    z_top = height / 2
    web_top = -3 + (9 + 7) * 0.29 / 0.96
    profile = s3d.poly(
        [
            (x_left, z_bottom),
            (x_inner, z_bottom),
            (x_inner, -7),
            (-3, -7),
            (web_top, 9),
            (x_right_inner, 9),
            (x_right_inner, 3),
            (x_right, 3),
            (x_right, z_top),
            (x_left, z_top),
        ]
    )
    part = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90)
    s3d.hole(part, bore_d, on=s3d.local(part, -9.5, 6.5, 0))
    return part
