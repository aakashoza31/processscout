import math

import sand3d as s3d


def latch_arm_alone():
    b0 = latch_arm_body()
    return s3d.assembly("latch_arm_alone", b0)


def latch_arm_body():
    return s3d.group(
        "latch_arm_body",
        s3d.transform(latch_arm("latch_arm"), x=0, y=0, z=6.5, rx=0, ry=0, rz=0),
    )


def latch_arm(
    name,
    length=50,
    width=18,
    thickness=13,
    nose_radius=6,
    hook_wall=5,
    window_left=-3,
    window_right=5,
    window_height=8.5,
    bore_d=3.5,
    skin=2.25,
):
    half = length / 2
    top = width / 2
    profile = s3d.poly(
        [
            (-half, top - 3.36),
            s3d.arc(center=(-half + 1, top - 3.36), r=1, start=180, end=245),
            (-14, 0),
            (18, 0),
            s3d.arc(center=(18, -2), r=2, start=90, end=0),
            (half - hook_wall, -top + 1),
            (half - hook_wall + 1, -top),
            (half - 1, -top),
            (half, -top + 1),
            (half, 3),
            s3d.arc(center=(half - nose_radius, 3), r=nose_radius, start=0, end=90),
            (-half + 2, top),
            s3d.arc(center=(-half + 2, top - 2), r=2, start=90, end=180),
            (-half, top - 3.36),
        ]
    )
    part = s3d.extrude(name, profile, thickness, both=True)
    part = window_cut(part, window_left, window_right, top, window_height, hook_wall)
    part = end_bores(part, bore_d, skin, thickness)
    return part


def window_cut(part, left, right, depth, height, slant):
    profile = s3d.poly(
        [
            (left - slant, -1),
            (right, -1),
            (right, depth + 1),
            (left, depth + 1),
            (left, 3),
            (left - slant, 0),
        ]
    )
    tool = s3d.extrude("window", profile, height, both=True)
    return s3d.cut(part, tool)


def end_bores(part, diameter, skin, thickness):
    s3d.hole(part, diameter, depth=skin, on=s3d.Frame((1, 4.5, thickness / 2)))
    s3d.hole(part, diameter, depth=skin, on=s3d.Frame((1, 4.5, -thickness / 2), normal=(0, 0, -1)))
    s3d.hole(part, 3, depth=2, on=s3d.Frame((-4.2, 2.4, thickness / 2)))
    return part
