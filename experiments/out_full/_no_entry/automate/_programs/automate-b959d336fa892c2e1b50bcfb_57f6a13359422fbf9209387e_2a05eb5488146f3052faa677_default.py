import math
import sand3d as s3d


def rotating_pipe_clamp():
    clamp_base = clamp_base_body()
    rotating_clamp = clamp_arm(clamp_base, "rotating_clamp", x=-26.11, y=-11.27, z=25.05, rz=16.86)
    return s3d.assembly("rotating_pipe_clamp", clamp_base, rotating_clamp)


def clamp_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_clamp = s3d.at(rotating_clamp_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_clamp, frame, kind="continuous")
    return rotating_clamp


def clamp_base_body():
    fixed_clamp_half_piece = s3d.transform(
        fixed_clamp_half("clamp_base_piece"), x=-2.61, y=6.76, z=12.82, rx=0, ry=0, rz=0
    )
    pivot_pin_piece = s3d.transform(pivot_pin("clamp_base_piece_pin"), x=-26.11, y=-11.27, z=12.93, rx=0, ry=0, rz=0)
    return s3d.group("clamp_base", fixed_clamp_half_piece, pivot_pin_piece)


def rotating_clamp_body(name):
    moving_clamp_arm_piece = s3d.transform(
        moving_clamp_arm(f"{name}_piece"), x=26.63, y=-2.01, z=-12.5, rx=0, ry=0, rz=0
    )
    return s3d.group(name, moving_clamp_arm_piece)


def fixed_clamp_half(name, width=62.91, depth=48.09, height=25.51, bore_d=37, pin_d=7, gap=6.5, lug_d=18.4, rim=0.965):
    cx = -0.33
    cy = -4.81
    lug_x = -23.37
    lug_y = -17.32
    lug_r = 6.68
    profile = s3d.poly(
        [
            (-31, -13),
            s3d.spline([(-31, -13), (-28, -6), (-22, 7), (-12, 16), (0, 20.5), (7, 19), (11, 16)]),
            (28.5, depth / 2),
            (width / 2, 10),
            (13.84, 7.08),
            s3d.arc(center=(cx, cy), r=bore_d / 2, start=40, end=190),
            (lug_x + lug_r, lug_y),
            s3d.arc(center=(lug_x, lug_y), r=lug_r, start=0, end=-180),
            (-31, -13),
        ]
    )
    body = s3d.extrude(name, profile, height - 0.51, both=True)
    s3d.hole(body, pin_d, on=(-23.5, -18.03))
    body = pivot_relief(body, lug_d, height - 0.51, 7.7, width)
    body = jaw_slot(body, width, gap)
    s3d.soften(body, rim)
    return body


def pivot_relief(body, diameter, height, web, width):
    x = -23.5
    y = -15.03
    relief = s3d.poly(
        [
            (-width, -width),
            (-width, y),
            (x - diameter / 2, y),
            s3d.arc(center=(x, y), r=diameter / 2, start=180, end=0),
            (0, y),
            (0, -width),
        ]
    )
    tool = s3d.at(s3d.extrude("pivot relief", relief, (height - web) / 2), z=web / 2)
    twin = s3d.transform(s3d.copy(tool), mirror="z")
    return s3d.cut(body, tool, twin)


def jaw_slot(body, width, gap):
    tool = s3d.at(s3d.extrude("jaw slot", s3d.rect(width, width), gap, both=True), x=width / 2 + 12)
    return s3d.cut(body, tool)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.25), 24.25, both=True))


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
