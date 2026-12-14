import sand3d as s3d
import math


def motor_driven_shaft_support():
    motor_plate_second = motor_plate_second_body()
    motor_unit = stepper_motor(motor_plate_second, "motor_unit", x=140.94, y=76, z=21.17, rx=90)
    rotating_shaft = axle(motor_plate_second, "rotating_shaft", x=140.94, y=51, z=21.17, rx=90)
    return s3d.assembly("motor_driven_shaft_support", motor_plate_second, motor_unit, rotating_shaft)


def stepper_motor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    motor_unit = s3d.at(motor_unit_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", motor_unit, frame, kind="continuous")
    return motor_unit


def axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_shaft = s3d.at(rotating_shaft_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_shaft, frame, kind="continuous")
    return rotating_shaft


def motor_plate_second_body():
    motor_mount_plate_piece = s3d.transform(motor_mount_plate("motor_mount_plate_piece"), x=-0.06, y=68.5, z=21.17)
    shaft_support_plate_piece = s3d.transform(
        shaft_support_plate("shaft_support_plate_piece"), x=-0.06, y=-116.5, z=21.17, rz=180
    )
    return s3d.group("motor_plate_second_body", motor_mount_plate_piece, shaft_support_plate_piece)


def motor_unit_body(name):
    motor_unit_piece = s3d.transform(nema_17(f"{name}_piece"), z=-12)
    return s3d.group(name, motor_unit_piece)


def rotating_shaft_body(name):
    rotating_shaft_piece = s3d.transform(drive_shaft(f"{name}_piece"), z=75, rx=90)
    return s3d.group(name, rotating_shaft_piece)


def nema_17(
    name,
    w=42.42,
    body_h=48,
    cap_h=8.75,
    cap_d=53,
    core_d=50,
    inset=0.1,
    boss_d=22,
    boss_h=2,
    shaft_d=5,
    shaft_len=22,
    flat_y=2,
    flat_len=15,
    hole_d=3,
    hole_pitch=31,
    hole_depth=6,
):
    top = (body_h - shaft_len - boss_h) / 2
    bottom = top - body_h
    housing = clipped_case(name, w, cap_d, cap_h, bottom)
    core = clipped_case("laminations", w - 2 * inset, core_d, body_h - 2 * cap_h, bottom + cap_h)
    front = clipped_case("front", w, cap_d, cap_h, top - cap_h)
    housing = s3d.join(housing, core, front)
    mounting_holes(housing, hole_d, hole_pitch, hole_depth, top)
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), z=top)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_len), z=top + boss_h)
    flat_tool = s3d.at(
        s3d.box("flat", shaft_d, shaft_d, flat_len), y=flat_y + shaft_d / 2, z=top + boss_h + shaft_len - flat_len
    )
    shaft = s3d.cut(shaft, flat_tool)
    return s3d.join(housing, boss, shaft)


def clipped_case(name, width, diameter, height, base):
    block = s3d.extrude(name, s3d.rect(width, width), height)
    limit = s3d.cylinder("corner_radius", diameter, height)
    return s3d.at(s3d.intersect(block, limit), z=base)


def mounting_holes(ob, diameter, pitch, depth, top):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.grid(2, 2, pitch, pitch).move(z=top))


def motor_mount_plate(name, length=324, thickness=15, height=42, bore_d=20, bolt_d=4, bolt_radius=15):
    plate = s3d.transform(s3d.extrude(name, s3d.rect(length, height), thickness, both=True), rx=90)
    bolt_frames = s3d.ring(4, bolt_radius, on=s3d.local(plate, 141, 0, 0, rx=90))
    s3d.hole(plate, bolt_d, depth=thickness, on=bolt_frames)
    s3d.hole(plate, bore_d, depth=14, csk=(bore_d + 2, 90), on=s3d.local(plate, 141, 0, 0, rx=90))
    return plate


def drive_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.0), 150.0, both=True), rx=90)


def shaft_support_plate(name, length=324, thickness=15, height=42, bore_d=10, bore_depth=14, bore_x=-141):
    plate = s3d.extrude(name, s3d.rect(length, height), thickness, both=True)
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, bore_d, depth=bore_depth, on=s3d.local(plate, bore_x, thickness / 2, 0, rx=-90))
    return plate
