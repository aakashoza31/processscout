import math

import sand3d as s3d


def lever_bracket_alone():
    b0 = lever_bracket_body()
    return s3d.assembly("lever_bracket_alone", b0)


def lever_bracket_body():
    return s3d.group(
        "lever_bracket_body",
        s3d.transform(lever_bracket("lever_bracket"), x=0, y=0, z=222.25, rx=0, ry=0, rz=0),
    )


def lever_bracket(
    name,
    w=510.92,
    t=25.4,
    h=444.5,
    pad_d=127,
    knob_d=101.6,
    left_x=-176.34,
    right_x=191.96,
    knob_x=176.31,
):
    bottom_z = -h / 2 + pad_d / 2
    knob_z = h / 2 - knob_d / 2
    left_wall = left_x - pad_d / 4
    inner_left = left_x + pad_d / 4
    right_wall = right_x + pad_d / 4
    inner_right = right_x - pad_d / 4
    rail_bottom = bottom_z + 4 * t
    rail_top = rail_bottom + 2 * t
    step_x = inner_left + 4.5 * t
    shoulder_z = knob_z - knob_d / 2
    attach_z = bottom_z + math.sqrt((pad_d / 2) ** 2 - (pad_d / 4) ** 2)
    outline = s3d.poly(
        [
            (left_wall, attach_z - t / 2),
            (left_wall, rail_bottom),
            (left_wall + 2 * t, rail_top),
            (step_x, rail_top),
            (step_x, shoulder_z),
            (right_wall, shoulder_z),
            (right_wall, attach_z - t / 2),
            (inner_right, attach_z - t / 2),
            (inner_right, rail_bottom),
            (inner_left, rail_bottom),
            (inner_left, attach_z - t / 2),
        ]
    )
    web = s3d.extrude(name, outline, t, both=True)
    web = add_pad(web, pad_d, t, left_x, bottom_z)
    web = add_pad(web, pad_d, t, right_x, bottom_z)
    web = add_pad(web, knob_d, t, knob_x, knob_z)
    arm_length = knob_x + w / 2
    arm = s3d.at(
        s3d.extrude("arm", s3d.rect(arm_length, t), t, both=True),
        x=knob_x - arm_length / 2,
        y=knob_z,
    )
    web = s3d.join(web, arm)
    return s3d.at(web, rx=90)


def add_pad(web, d, t, x, z):
    pad = s3d.at(s3d.extrude("pad", s3d.circle(d), t, both=True), x=x, y=z)
    return s3d.join(web, pad)
