import math
import sand3d as s3d


def pedestal_robotic_gripper():
    pedestal = pedestal_body()
    rotating_arm = robot_arm(pedestal, "rotating_arm", x=-45.56, y=-4.36, z=159.99, rz=11.81)
    gripper = spinning_gripper(rotating_arm, "gripper", x=94.56, y=11.77, z=8.85, rz=168.19)
    return s3d.assembly("pedestal_robotic_gripper", pedestal, rotating_arm, gripper)


def robot_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_arm = s3d.at(rotating_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_arm, frame, kind="continuous")
    return rotating_arm


def spinning_gripper(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    gripper = s3d.at(gripper_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", gripper, frame, kind="continuous")
    return gripper


def pedestal_body():
    base_piece = s3d.transform(base("base"), x=-45.46, y=-4.34, z=4.99, rz=11.81)
    pillar_piece = s3d.transform(pillar("pillar"), x=-45.56, y=-4.36, z=84.99)
    return s3d.group("pedestal", base_piece, pillar_piece)


def rotating_arm_body(name):
    servo_motor_piece = s3d.transform(servo_motor(f"{name}_servo_motor"), x=94.92, y=6.68, z=0.5, rz=4.03)
    arm_piece = s3d.transform(arm(f"{name}_arm"), x=38.9, y=2.74, z=-5, rz=4.03)
    return s3d.group(name, servo_motor_piece, arm_piece)


def gripper_body(name):
    servo_horn_piece = s3d.transform(servo_horn(f"{name}_servo_horn"), x=6.3, y=0, z=7.15)
    servo_output_gear_piece = s3d.transform(servo_output_gear(f"{name}_servo_output_gear"), x=0, y=0, z=3.53)
    claw_piece = s3d.transform(claw(f"{name}_claw"), x=0, y=0, z=19.1, ry=90)
    return s3d.group(name, servo_horn_piece, servo_output_gear_piece, claw_piece)


def base(name, w=100, d=50, t=10, shaft_d=10, shaft_l=10):
    plate = s3d.extrude(name, s3d.rect(w, d, r=5), t, both=True)
    return plate


def pillar(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.0), 150.0, both=True))


def servo_horn(
    name,
    *,
    length=19.5,
    hub_d=6.9,
    height=3.9,
    tip_d=4.01,
    arm_t=1.5,
    hub_x=-6.3,
    hole_d=1.2,
    pitch=1.96,
    bore_d=1.5,
    upper_d=4.65,
    lower_d=5,
    upper_depth=1,
    lower_depth=1.85,
    slope=0.06,
):
    tip_x = length / 2 - tip_d / 2
    root_r = tip_d / 2 + slope * (tip_x - hub_x)
    outline = s3d.poly(
        [
            (hub_x, -root_r),
            (tip_x, -tip_d / 2),
            s3d.arc(center=(tip_x, 0), r=tip_d / 2, start=270, end=450),
            (hub_x, root_r),
        ]
    )
    arm = s3d.at(s3d.extrude(name, outline, arm_t, both=True), z=(height - arm_t) / 2)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), height, both=True), x=hub_x)
    part = s3d.join(arm, hub)
    arm_holes(part, hole_d, pitch, tip_x, height)
    hub_bores(part, hub_x, height, bore_d, upper_d, lower_d, upper_depth, lower_depth)
    return part


def arm_holes(part, diameter, pitch, tip_x, height):
    frames = s3d.grid(6, 1, pitch, on=s3d.Frame(origin=(tip_x - pitch * 5 / 2, 0, height / 2)))
    return s3d.hole(part, diameter, on=frames)


def hub_bores(part, x, height, bore_d, upper_d, lower_d, upper_depth, lower_depth):
    top = s3d.Frame(origin=(x, 0, height / 2))
    bottom = s3d.Frame(origin=(x, 0, -height / 2), normal=(0, 0, -1))
    s3d.hole(part, bore_d, on=top)
    s3d.hole(part, upper_d, depth=upper_depth, on=top)
    s3d.hole(part, lower_d, depth=lower_depth, on=bottom)
    return part


def servo_output_gear(name, diameter=5, height=7.05, bore_d=1.5, tooth_d=0.16, tooth_radius=2.42):
    gear = s3d.extrude(name, s3d.circle(diameter - tooth_d), height, both=True)
    tooth = s3d.extrude(name + "_tooth", s3d.circle(tooth_d), height, both=True)
    teeth = s3d.at(tooth, on=s3d.ring(32, tooth_radius))
    s3d.join(gear, teeth)
    s3d.hole(gear, bore_d)
    return gear


def servo_motor(
    name,
    width=12.3,
    depth=22.5,
    height=26.7,
    ear_span=32.4,
    ear_t=2.5,
    ear_z=3.6,
    bore_pitch=27.7,
    mount_d=2.2,
    boss_d=12.19,
    boss_h=4.2,
    boss_y=5.1,
    lobe_d=5.5,
    lobe_y=-1.56,
    output_d=5,
    edge_r=0.4,
):
    top = height / 2 - boss_h
    bottom = -height / 2
    case = s3d.at(
        s3d.extrude(name, s3d.rect(width, depth, r=edge_r), top - bottom, both=True),
        z=(top + bottom) / 2,
    )
    ears = s3d.at(s3d.extrude("ears", s3d.rect(width, ear_span), ear_t, both=True), z=ear_z)
    case = s3d.join(case, ears)
    mounting_holes(case, mount_d, bore_pitch, ear_span, ear_z + ear_t / 2, ear_t)
    boss = s3d.at(s3d.extrude("boss", s3d.circle(boss_d), boss_h, both=True), y=boss_y, z=top + boss_h / 2)
    lobe = s3d.at(s3d.extrude("lobe", s3d.circle(lobe_d), boss_h, both=True), y=lobe_y, z=top + boss_h / 2)
    boss = s3d.join(boss, lobe)
    s3d.fillet(boss, edge_r, edges="top")
    case = s3d.join(case, boss)
    s3d.hole(case, output_d, on=s3d.local(case, 0, boss_y, height / 2), depth=boss_h)
    return case


def mounting_holes(ob, diameter, pitch, span, top, thickness):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.local(ob, 0, 0, top))
    s3d.hole(ob, diameter, on=frames, depth=thickness)
    slit = s3d.at(
        s3d.extrude("slit", s3d.rect(diameter / 2, span - pitch), thickness, both=True),
        y=span / 2,
        z=top - thickness / 2,
    )
    opposite = s3d.transform(s3d.copy(slit), mirror="y")
    s3d.cut(ob, slit, opposite)


def claw(name):
    return s3d.extrude(name, s3d.rect(20.0, 20.0), 110.0, both=True)


def arm(name, length=100, width=30, thickness=10, bore_d=20, bore_x=-39):
    bar = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(bar, bore_d, on=(bore_x, 0))
    return bar
