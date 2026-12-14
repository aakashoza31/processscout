import math

import sand3d as s3d


def lower_mounting_bracket_alone():
    b0 = lower_mounting_bracket_body()
    return s3d.assembly("lower_mounting_bracket_alone", b0)


def lower_mounting_bracket_body():
    return s3d.group(
        "lower_mounting_bracket_body",
        s3d.transform(
            lower_mounting_bracket("lower_mounting_bracket"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0
        ),
    )


def lower_mounting_bracket(name, w=317.5, d=139.7, t=12.7):
    half_w = w / 2
    half_d = d / 2
    inner_x = 70
    shoulder_y = 7.41
    outline = s3d.poly(
        [
            (-half_w, -half_d),
            (-inner_x, shoulder_y),
            (inner_x, shoulder_y),
            (half_w, -half_d),
            (half_w, half_d),
            (-half_w, half_d),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    return plate
