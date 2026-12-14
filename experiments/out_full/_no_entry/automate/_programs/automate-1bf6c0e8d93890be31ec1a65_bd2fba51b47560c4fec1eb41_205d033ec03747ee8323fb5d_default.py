import math
import sand3d as s3d


def motorized_turntable_stand():
    stand = stand_body()
    tool_carriage = carriage(stand, "tool_carriage", x=-228.6, z=863.6, ry=90, rz=180)
    turntable_rotor = rotary_platform(stand, "turntable_rotor", z=355.6)
    return s3d.assembly("motorized_turntable_stand", stand, tool_carriage, turntable_rotor)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    tool_carriage = s3d.at(tool_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", tool_carriage, frame, kind="prismatic", range=(-50.8, 50.8))
    return tool_carriage


def rotary_platform(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    turntable_rotor = s3d.at(turntable_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", turntable_rotor, frame, kind="continuous")
    return turntable_rotor


def stand_body():
    motor_mount_1 = s3d.transform(motor_mount("motor_mount_1"), x=127, y=0, z=203.2, rz=90)
    upright_1 = s3d.transform(block("upright_1", 50.8, 101.6, 1422.4), x=279.4, y=0, z=863.6, rz=90)
    diagonal_support_1 = s3d.transform(diagonal_support("diagonal_support_1"), x=-254, y=152.4, z=228.6, rx=-90)
    stand_foot_1 = s3d.transform(block("stand_foot_1", 101.6, 101.6, 50.8), x=228.6, y=-279.4, z=25.4)
    crossbar_1 = s3d.transform(block("crossbar_1", 660.4, 101.6, 50.8), x=228.6, y=0, z=76.2, rz=90)
    crossbar_2 = s3d.transform(block("crossbar_2", 660.4, 101.6, 50.8), z=1600.2)
    motor_mount_2 = s3d.transform(motor_mount("motor_mount_2"), x=-127, y=0, z=203.2, rz=-90)
    stand_foot_2 = s3d.transform(block("stand_foot_2", 101.6, 101.6, 50.8), x=-228.6, y=279.4, z=25.4)
    diagonal_support_2 = s3d.transform(diagonal_support("diagonal_support_2"), x=-254, y=-152.4, z=228.6)
    diagonal_support_3 = s3d.transform(diagonal_support("diagonal_support_3"), x=254, y=-152.4, z=228.6)
    crossbar_3 = s3d.transform(block("crossbar_3", 660.4, 101.6, 50.8), z=127)
    upright_2 = s3d.transform(block("upright_2", 50.8, 101.6, 1422.4), x=-279.4, z=863.6, rz=90)
    drive_motor_piece = s3d.transform(drive_motor("drive_motor_piece"), z=254)
    stand_foot_3 = s3d.transform(block("stand_foot_3", 101.6, 101.6, 50.8), x=228.6, y=279.4, z=25.4)
    diagonal_support_4 = s3d.transform(diagonal_support("diagonal_support_4"), x=254, y=152.4, z=228.6, rx=-90)
    crossbar_4 = s3d.transform(block("crossbar_4", 660.4, 101.6, 50.8), x=-228.6, z=76.2, rz=90)
    stand_foot_4 = s3d.transform(block("stand_foot_4", 101.6, 101.6, 50.8), x=-228.6, y=-279.4, z=25.4)
    return s3d.group(
        "stand",
        motor_mount_1,
        upright_1,
        diagonal_support_1,
        stand_foot_1,
        crossbar_1,
        crossbar_2,
        motor_mount_2,
        stand_foot_2,
        diagonal_support_2,
        diagonal_support_3,
        crossbar_3,
        upright_2,
        drive_motor_piece,
        stand_foot_3,
        diagonal_support_4,
        crossbar_4,
        stand_foot_4,
    )


def tool_carriage_body(name):
    piece = s3d.transform(tool_rest(f"{name}_piece"), x=12.7, z=-228.6, ry=-90)
    return s3d.group(name, piece)


def turntable_rotor_body(name):
    piece = s3d.transform(turntable(f"{name}_piece"), z=25.4)
    return s3d.group(name, piece)


def motor_mount(name, width=50.8, span=101.6):
    profile = s3d.poly([(0, -span / 2), (0, span / 2), (-span, span / 2)])
    body = s3d.extrude(name, profile, width, both=True)
    return s3d.at(body, ry=90, z=-span / 2)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def diagonal_support(name, thickness=50.8, span=254):
    half = span / 2
    end = 2 * thickness * math.sqrt(2) - half
    section = s3d.poly([(half, -half), (half, end), (end, half), (-half, half)])
    part = s3d.extrude(name, section, thickness, both=True)
    return s3d.at(part, ry=90)


def tool_rest(name, length=558.8, width=101.6, height=76.2):
    thickness = height - width / 4
    bottom = -height / 2 + width / 4
    bar = s3d.at(s3d.extrude(name, s3d.rect(length, width), thickness), z=bottom)
    end_notches(bar, length, width / 2, thickness, bottom)
    point = s3d.at(s3d.cone("point", 0, width / 4, d2=width / 2), z=-height / 2)
    return s3d.join(bar, point)


def end_notches(bar, length, size, thickness, bottom):
    tool = s3d.at(s3d.box("end notch", size, size, thickness), x=(length - size) / 2, z=bottom)
    opposite = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(bar, tool, opposite)


def drive_motor(name, diameter=152.4, body_height=177.8, shaft_d=12.7, shaft_length=25.4):
    body = s3d.extrude("housing", s3d.circle(diameter), body_height, both=True)
    s3d.fillet(body, 25.4, edges="top bottom")
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_length), z=body_height / 2)
    s3d.join(body, shaft)
    return s3d.transform(body, z=-12.7)


def turntable(name, diameter=152.4, thickness=50.8):
    base = s3d.at(s3d.cylinder("base", diameter, thickness / 2), z=-thickness / 2)
    hub = s3d.at(s3d.cone("hub", diameter / 3, thickness / 2, d2=0), z=0)
    return s3d.join(base, hub)
