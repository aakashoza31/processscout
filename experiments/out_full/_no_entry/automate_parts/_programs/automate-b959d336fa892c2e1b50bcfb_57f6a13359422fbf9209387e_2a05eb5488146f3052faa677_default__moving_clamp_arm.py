import math

import sand3d as s3d


def moving_clamp_arm_alone():
    b0 = moving_clamp_arm_body()
    return s3d.assembly("moving_clamp_arm_alone", b0)


def moving_clamp_arm_body():
    return s3d.group(
        "moving_clamp_arm_body",
        s3d.transform(moving_clamp_arm("moving_clamp_arm"), x=0, y=0, z=12.51, rx=0, ry=0, rz=0),
    )


def moving_clamp_arm(
    name,
    w=74.01,
    d=30.64,
    h=25.01,
    bore_d=37,
    mount_d=9.5,
    pin_d=6.25,
    end_pitch=52.9,
    end_y=2.01,
    jaw_y=11.79,
    rim=2,
    slot_h=8,
    slot_y=-3.28,
    slot_z=0.36,
    relief_depth=5.5,
):
    r = (w - end_pitch) / 2
    left = -end_pitch / 2 - 0.18
    right = left + end_pitch
    jaw_x = -0.6
    tip = bore_d / 2 + rim * 2
    neck = bore_d / 2
    outline = s3d.poly(
        [
            (-slot_h, -d / 2),
            (slot_h, -d / 2),
            s3d.arc(center=(right, end_y), r=r, start=-72, end=90),
            (jaw_x + tip, end_y + r),
            (jaw_x + neck, jaw_y - rim * 2),
            (jaw_x - neck, jaw_y - rim * 2),
            (jaw_x - tip, end_y + r),
            (left, end_y + r),
            s3d.arc(center=(left, end_y), r=r, start=90, end=252),
        ]
    )
    arm = s3d.extrude(name, outline, h, both=True)
    s3d.hole(arm, bore_d, on=(jaw_x, jaw_y))
    s3d.fillet(arm, rim, edges="top bottom")
    s3d.hole(arm, mount_d, on=(right, end_y))
    s3d.hole(arm, pin_d, on=(left, end_y))
    fork_cut(arm, w, d, slot_h, slot_y, slot_z)
    cross_opening(arm, right, end_y, r, mount_d, slot_h)
    tool = s3d.extrude("underside relief", s3d.rect(mount_d, d), relief_depth)
    s3d.at(tool, x=left, y=slot_y + d / 2, z=-h / 2)
    s3d.cut(arm, tool)
    return arm


def fork_cut(arm, w, d, height, back, z):
    tool = s3d.extrude("fork slot", s3d.rect(w, d), height, both=True)
    s3d.at(tool, x=-w / 2, y=back + d / 2, z=z)
    s3d.cut(arm, tool)


def cross_opening(arm, x, y, r, width, height):
    tool = s3d.extrude("cross opening", s3d.ellipse(width + height / 2, height), r * 4, both=True)
    s3d.at(tool, x=x, y=y, rx=90)
    s3d.cut(arm, tool)
