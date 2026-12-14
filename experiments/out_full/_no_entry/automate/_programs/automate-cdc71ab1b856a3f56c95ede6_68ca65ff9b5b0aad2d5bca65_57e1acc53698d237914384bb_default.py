import sand3d as s3d
import math


def folding_screen():
    part_f = part_f_body()
    swinging_arms = screen_linkage(part_f, "swinging_arms", x=649.97, y=1252.5, z=2352.54, ry=90)
    return s3d.assembly("folding_screen", part_f, swinging_arms, swinging_arms=swinging_arms)


def screen_linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_arms = s3d.at(swinging_arms_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swinging_arms, frame, kind="continuous")
    return swinging_arms


def part_f_body():
    center_support_piece = s3d.transform(block("center_support_piece", 95, 45, 2210), x=-0.03, y=1252.5, z=1200.04)
    panel_rail_1 = s3d.transform(block("part_f_body_panel_rail_1", 1200, 45, 95), x=-0.03, y=1252.5, z=2352.54)
    pivot_sleeve_1 = s3d.transform(pivot_sleeve("part_f_body_pivot_sleeve_1"), x=624.97, y=1252.5, z=2352.54)
    screen_panel_piece = s3d.transform(screen_panel("screen_panel"), x=-0.03, y=1221, z=1200.04)
    panel_rail_2 = s3d.transform(block("part_f_body_panel_rail_2", 1200, 45, 95), x=-0.03, y=1252.5, z=47.54)
    pivot_sleeve_2 = s3d.transform(pivot_sleeve("part_f_body_pivot_sleeve_2"), x=-625.03, y=1252.5, z=2352.54)
    return s3d.group(
        "part_f_body",
        center_support_piece,
        panel_rail_1,
        pivot_sleeve_1,
        screen_panel_piece,
        panel_rail_2,
        pivot_sleeve_2,
    )


def swinging_arms_body(name):
    pivot_arm_1 = s3d.transform(pivot_arm(f"{name}_pivot_arm_1"), x=0, y=-1252.5, z=-1277.5, ry=90)
    end_rod_piece = s3d.transform(end_rod(f"{name}_end_rod"), x=0, y=-2505, z=-650, ry=90)
    pivot_arm_2 = s3d.transform(pivot_arm(f"{name}_pivot_arm_2"), x=0, y=-1252.5, z=-22.5, ry=90)
    return s3d.group(name, pivot_arm_1, end_rod_piece, pivot_arm_2)


def pivot_arm(name, width=45, length=2600, height=95, bore_d=25):
    arm = s3d.extrude(name, s3d.slot(length, height), width, both=True)
    s3d.hole(arm, bore_d, on=(length / 2 - height / 2, 0))
    arm = s3d.at(arm, rx=90, rz=90)
    return arm


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def end_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.0), 1210.0, both=True), ry=90)


def pivot_sleeve(name):
    ob = s3d.extrude(name, s3d.circle(25.0), 50.0, both=True)
    s3d.hole(ob, 23.5)
    return s3d.at(ob, ry=90)


def screen_panel(name, w=1200, t=18, h=2400):
    panel = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    face = panel.face("+Y")
    s3d.hole(panel, 1.5, on=s3d.grid(6, 11, w / 7, h / 12, on=face))
    return panel
