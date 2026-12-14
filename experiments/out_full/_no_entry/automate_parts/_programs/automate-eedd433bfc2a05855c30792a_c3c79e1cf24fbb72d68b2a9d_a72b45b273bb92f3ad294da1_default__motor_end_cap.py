import math

import sand3d as s3d


def motor_end_cap_alone():
    b0 = motor_end_cap_body()
    return s3d.assembly("motor_end_cap_alone", b0)


def motor_end_cap_body():
    return s3d.group(
        "motor_end_cap_body",
        s3d.transform(motor_end_cap("motor_end_cap"), x=0, y=0, z=7.83, rx=0, ry=0, rz=0),
    )


def motor_end_cap(
    name,
    diameter=31.75,
    height=15.66,
    body_d=31.24,
    body_bottom=-6.31,
    shoulder_z=0.81,
    flange_z=3.7,
    neck_d=23.9,
    lip_d=25,
    neck_top=5.16,
    lip_bottom=5.46,
    lip_top=7.54,
    top_bore=21.34,
    top_depth=5.14,
    bottom_bore=22.96,
    bottom_depth=2.79,
    foot_d=28.75,
    foot_tip=28.19,
    foot_bevel=0.16,
    top_slope=0.93,
    bottom_slope=0.51,
):
    low = -height / 2
    high = height / 2
    upper_floor = high - top_depth
    lower_floor = low + foot_bevel + bottom_depth
    outline = [
        (0, lower_floor - bottom_slope),
        (bottom_bore / 2, lower_floor),
        (bottom_bore / 2, low + foot_bevel),
        (foot_tip / 2, low),
        (foot_d / 2, low + foot_bevel),
        (foot_d / 2, body_bottom),
        (body_d / 2, body_bottom),
        (body_d / 2, shoulder_z),
        (diameter / 2, shoulder_z),
        (diameter / 2, flange_z),
        (neck_d / 2, flange_z),
        (neck_d / 2, neck_top),
        (lip_d / 2, lip_bottom),
        (lip_d / 2, lip_top),
        (neck_d / 2, high),
        (top_bore / 2, high),
        (top_bore / 2, upper_floor),
        (0, upper_floor + top_slope),
    ]
    return s3d.revolve(name, s3d.poly(outline))
