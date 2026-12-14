import math

import sand3d as s3d


def sliding_jaw_clamp():
    part_a = part_a_body()
    moving_jaw = jaw(part_a, "moving_jaw", x=-29.52, y=0.04, z=49.64)
    return s3d.assembly("sliding_jaw_clamp", part_a, moving_jaw)


def jaw(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_jaw = s3d.at(moving_jaw_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_jaw, frame, kind="prismatic", range=(-37.7, 33.3))
    return moving_jaw


def part_a_body():
    fixed_jaw_piece = s3d.transform(fixed_jaw("part_a_body_fixed_jaw"), x=-0.02, y=0.04, z=76.98, rx=0, ry=0, rz=0)
    guide_rod_piece = s3d.transform(guide_rod("part_a_body_guide_rod"), x=-29.52, y=0.04, z=37.48, rx=-90, ry=0, rz=0)
    return s3d.group("part_a_body", fixed_jaw_piece, guide_rod_piece)


def moving_jaw_body(name):
    moving_jaw_piece = s3d.transform(sliding_jaw(f"{name}_piece"), x=29.5, y=0, z=-6, rx=180, ry=0, rz=0)
    return s3d.group(name, moving_jaw_piece)


def fixed_jaw(
    name,
    length=75,
    width=12,
    height=12,
    ramp_length=30,
    tip_height=2.5,
    through_d=6,
    small_d=3,
    bottom_d=5,
    small_depth=5,
    bottom_depth=4,
    bore_x=-0.5,
    bore_y=0.09,
    small_x=-8.5,
    bottom_x=-29.5,
):
    profile = s3d.poly(
        [
            (-length / 2, -height / 2),
            (length / 2, -height / 2),
            (length / 2, -height / 2 + tip_height),
            (length / 2 - ramp_length, height / 2),
            (-length / 2, height / 2),
        ]
    )
    jaw = s3d.at(s3d.extrude(name, profile, width, both=True), rx=90)
    jaw = jaw_bores(
        jaw,
        height,
        through_d,
        small_d,
        bottom_d,
        small_depth,
        bottom_depth,
        bore_x,
        bore_y,
        small_x,
        bottom_x,
    )
    return jaw


def jaw_bores(
    jaw,
    height,
    through_d,
    small_d,
    bottom_d,
    small_depth,
    bottom_depth,
    bore_x,
    bore_y,
    small_x,
    bottom_x,
):
    s3d.hole(jaw, through_d, on=s3d.Frame((bore_x, bore_y, height / 2)), depth=height)
    s3d.hole(jaw, small_d, on=s3d.Frame((small_x, 0, height / 2)), depth=small_depth)
    s3d.hole(
        jaw,
        bottom_d,
        on=s3d.Frame((bottom_x, 0, -height / 2), normal=(0, 0, -1)),
        depth=bottom_depth,
    )
    return jaw


def guide_rod(name, length=75, main_d=6, tip_d=5, tip_length=6):
    main_length = length - tip_length
    main = s3d.at(s3d.extrude(name, s3d.circle(main_d), main_length, both=True), rx=90, y=tip_length / 2)
    tip = s3d.at(
        s3d.extrude(name, s3d.circle(tip_d), tip_length, both=True),
        rx=90,
        y=-length / 2 + tip_length / 2,
    )
    return s3d.join(main, tip)


def sliding_jaw(
    name,
    length=75,
    width=12,
    height=12,
    bore_d=6,
    bore_pitch=30,
    ramp_run=30,
    tip_height=2.5,
    bore_end=8,
):
    half_l = length / 2
    half_h = height / 2
    profile = s3d.poly(
        [
            (-half_l, -half_h),
            (half_l, -half_h),
            (half_l, -half_h + tip_height),
            (half_l - ramp_run, half_h),
            (-half_l, half_h),
        ]
    )
    jaw = s3d.at(s3d.extrude(name, profile, width, both=True), rx=90)
    return sliding_jaw_jaw_bores(jaw, bore_d, bore_pitch, -half_l + bore_end + bore_pitch / 2)


def sliding_jaw_jaw_bores(jaw, diameter, pitch, center):
    return s3d.hole(jaw, diameter, on=s3d.grid(2, 1, pitch).move(x=center))
