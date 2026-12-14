import math

import sand3d as s3d


def red_hinge_bracket_alone():
    b0 = red_hinge_bracket_body()
    return s3d.assembly("red_hinge_bracket_alone", b0)


def red_hinge_bracket_body():
    return s3d.group(
        "red_hinge_bracket_body",
        s3d.transform(red_hinge_bracket("red_hinge_bracket"), x=0, y=0, z=12.76, rx=0, ry=0, rz=0),
    )


def red_hinge_bracket(
    name,
    diameter=20,
    height=25.51,
    foot_d=16.5,
    foot_h=6.7,
    gap=12.46,
    floor_z=-2.36,
    crown_z=2.74,
    bore_d=11.55,
    pin_d=3.5,
    pin_z=8.74,
):
    bottom = -height / 2
    shoulder = bottom + foot_h
    taper_h = (diameter - foot_d) / 2
    part = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, bottom),
                (foot_d / 2, bottom),
                (foot_d / 2, shoulder),
                (diameter / 2, shoulder + taper_h),
                (diameter / 2, height / 2),
                (0, height / 2),
            ]
        ),
    )
    part = round_crown(part, diameter, height, crown_z)
    part = fork_slot(part, gap, diameter, height, floor_z)
    part = s3d.hole(part, bore_d, on=s3d.Frame((0, 0, bottom), (0, 0, -1)), depth=floor_z - bottom)
    part = s3d.hole(part, pin_d, on=s3d.Frame((-diameter / 2, 0, pin_z), (-1, 0, 0)))
    return part


def round_crown(part, diameter, height, crown_z):
    crown = s3d.extrude("crown_limit", s3d.circle(diameter), diameter, both=True)
    crown = s3d.at(crown, ry=90, z=crown_z)
    lower = s3d.at(s3d.box("lower_limit", diameter, diameter, height / 2 + crown_z), z=-height / 2)
    return s3d.intersect(part, s3d.join(lower, crown))


def fork_slot(part, gap, diameter, height, floor_z):
    tool = s3d.at(s3d.box("fork_slot", gap, diameter, height), z=floor_z)
    return s3d.cut(part, tool)
