import math

import sand3d as s3d


def lever_arm_alone():
    b0 = lever_arm_body()
    return s3d.assembly("lever_arm_alone", b0)


def lever_arm_body():
    return s3d.group(
        "lever_arm_body",
        s3d.transform(lever_arm("lever_arm"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def lever_arm(
    name, length=152.4, width=12.7, height=19.05, notch_w=19.05, notch_depth=8.636, bore_d=6.4
):
    half = length / 2
    half_h = height / 2
    left_inner = -half + width
    right_inner = left_inner + notch_w
    shoulder = half_h - notch_depth
    profile = s3d.poly(
        [
            (-half, -half_h),
            (half, -half_h),
            (half, half_h),
            (right_inner, half_h),
            (right_inner, shoulder),
            (left_inner, shoulder),
            (left_inner, half_h),
            (-half, half_h),
        ]
    )
    arm = s3d.extrude(name, profile, width, both=True)
    s3d.at(arm, rx=90)
    s3d.hole(arm, bore_d, on=s3d.Frame((length / 2 - width, 0, 0.39), normal=(0, 1, 0)))
    return arm
