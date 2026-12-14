import math

import sand3d as s3d


def perforated_arm_alone():
    b0 = perforated_arm_body()
    return s3d.assembly("perforated_arm_alone", b0)


def perforated_arm_body():
    return s3d.group(
        "perforated_arm_body",
        s3d.transform(perforated_arm("perforated_arm"), x=0, y=0, z=63.5, rx=0, ry=0, rz=0),
    )


def perforated_arm(
    name,
    w=10.16,
    d=12.7,
    length=127,
    channel=3.81,
    bottom_r=3.81,
    hole_d=6.35,
    pitch=16.51,
    slot_length=12.7,
    small_d=5.08,
    small_z=48.26,
    round_z=35.56,
    low_z=-40.64,
):
    top = length / 2 - w / 2
    bottom = -length / 2
    profile = s3d.poly(
        [
            (-w / 2, bottom + bottom_r),
            s3d.arc(center=(-w / 2 + bottom_r, bottom + bottom_r), r=bottom_r, start=180, end=270),
            (w / 2 - bottom_r, bottom),
            s3d.arc(center=(w / 2 - bottom_r, bottom + bottom_r), r=bottom_r, start=270, end=360),
            (w / 2, top),
            s3d.arc(center=(0, top), r=w / 2, start=0, end=180),
        ]
    )
    arm = s3d.at(s3d.extrude(name, profile, d, both=True), rx=90)
    arm = channel_cut(arm, w, channel, length, d)
    arm = perforations(
        arm, hole_d, pitch, slot_length, round_z, low_z, small_d, small_z, top, bottom_r, w, d
    )
    return arm


def channel_cut(arm, w, gap, length, d):
    floor = -length / 2 + d
    tool = s3d.at(s3d.box("channel", w, gap, length - d), z=floor)
    return s3d.cut(arm, tool)


def perforations(
    arm, diameter, pitch, slot_length, round_z, low_z, small_d, small_z, top, bottom_r, w, d
):
    plane = s3d.Frame((0, d / 2, 0), normal=(0, 1, 0))
    frames = s3d.grid(1, 4, 0, pitch, on=plane).move(y=(round_z + low_z) / 2)
    s3d.pocket(arm, s3d.slot(slot_length, diameter), on=frames.turn(rz=90), depth=d)
    s3d.hole(arm, diameter, on=plane.move(y=round_z))
    s3d.hole(arm, diameter, on=plane.move(y=low_z))
    s3d.hole(arm, small_d, on=plane.move(x=-(w / 2 - bottom_r), y=small_z))
    s3d.hole(arm, 2 * bottom_r, on=plane.move(y=top))
    return arm
