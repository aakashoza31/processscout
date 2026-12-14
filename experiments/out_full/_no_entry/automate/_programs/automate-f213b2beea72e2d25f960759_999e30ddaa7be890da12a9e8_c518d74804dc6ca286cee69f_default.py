import math
import sand3d as s3d


def hand_lever_tool():
    pivot_housing = pivot_housing_body()
    part_a_body = left_pivot(pivot_housing, "part_a_body", x=25.36, y=-50.93, z=6.88, rx=-179.64, ry=-1.09, rz=12.43)
    part_g_body = right_pivot(pivot_housing, "part_g_body", x=-1.36, y=-56.83, z=6.36, rx=-179.64, ry=-1.09, rz=12.43)
    left_handle_arm = arm(part_a_body, "left_handle_arm", rz=-0.15)
    right_handle_arm = spinning_arm(part_g_body, "right_handle_arm", rz=-0.2)
    return s3d.assembly("hand_lever_tool", pivot_housing, part_a_body, part_g_body, left_handle_arm, right_handle_arm)


def left_pivot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_a_body = s3d.at(part_a_body_body("part_a_body"), on=frame)
    s3d.joint(f"{name}_spin", part_a_body, frame, kind="continuous")
    return part_a_body


def right_pivot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_g_body = s3d.at(part_g_body_body("part_g_body"), on=frame)
    s3d.joint(f"{name}_spin", part_g_body, frame, kind="continuous")
    return part_g_body


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_handle = s3d.at(left_handle_arm_body("left_handle_arm"), on=frame)
    s3d.joint(f"{name}_spin", left_handle, frame, kind="continuous")
    return left_handle


def spinning_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    right_handle = s3d.at(right_handle_arm_body("right_handle_arm"), on=frame)
    s3d.joint(f"{name}_spin", right_handle, frame, kind="continuous")
    return right_handle


def pivot_housing_body():
    sleeve_bushing = s3d.transform(
        sleeve_bushing_part("pivot_housing_sleeve_bushing"), x=25.36, y=-50.93, z=6.88, rx=0.59, ry=-0.99, rz=0
    )
    left_pivot_pin = s3d.transform(
        rod("pivot_housing_left_pivot_pin", 3.9, 12), x=-1.36, y=-56.83, z=6.36, rx=0.59, ry=-0.99, rz=0
    )
    right_pivot_pin = s3d.transform(
        rod("pivot_housing_right_pivot_pin", 3.9, 12), x=25.36, y=-50.93, z=6.88, rx=0.59, ry=-0.99, rz=0
    )
    pivot_bracket_piece = s3d.transform(
        pivot_bracket("pivot_housing_pivot_bracket"), x=0.06, y=0.22, z=7.12, rx=0.36, ry=-1.09, rz=12.43
    )
    second_sleeve_bushing = s3d.transform(
        second_sleeve_bushing_part("pivot_housing_second_sleeve_bushing"),
        x=-1.36,
        y=-56.83,
        z=6.36,
        rx=0.59,
        ry=-0.99,
        rz=0,
    )
    return s3d.group(
        "pivot_housing", sleeve_bushing, left_pivot_pin, right_pivot_pin, pivot_bracket_piece, second_sleeve_bushing
    )


def part_a_body_body(name):
    piece = s3d.transform(pivot_bushing(f"{name}_piece"), rz=-0.15)
    return s3d.group(name, piece)


def part_g_body_body(name):
    piece = s3d.transform(second_pivot_bushing(f"{name}_piece"), rz=36.92)
    return s3d.group(name, piece)


def left_handle_arm_body(name):
    piece = s3d.transform(left_handle(f"{name}_piece"), x=5.61, y=-54.71, rx=180)
    return s3d.group(name, piece)


def right_handle_arm_body(name):
    piece = s3d.transform(right_handle(f"{name}_piece"), x=-5.61, y=-54.71, rx=180)
    return s3d.group(name, piece)


def pivot_bushing(name, bore=6.2, d=7.4, length=5.2):
    return tube(name, d, length, bore)


def sleeve_bushing_part(name, bore=3.9, d=5.4, length=6):
    return tube(name, d, length, bore)


def second_pivot_bushing(name, bore=6.2, d=7.4, length=5.2):
    return tube(name, d, length, bore)


def second_sleeve_bushing_part(name, bore=3.9, d=5.4, length=6):
    return tube(name, d, length, bore)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def left_handle(
    name,
    w=25.14,
    length=119.93,
    t=12,
    tail_t=5.2,
    eye_d=8,
    eye_outer=10.5,
    tip_d=14.23,
    eye_x=-5.61,
    eye_y=-54.71,
    tip_x=-0.34,
    tip_y=52.85,
    shoulder_x=7.57,
    shoulder_y=2.83,
):
    r = tip_d / 2
    upper = [
        (-w / 2, -2.6),
        (-7.43, 53.5),
        s3d.arc(center=(tip_x, tip_y), r=r, start=175, end=5),
        (w / 2, shoulder_y),
        s3d.arc(center=(shoulder_x, shoulder_y), r=5, start=0, end=-60),
        (7.76, -6.81),
    ]
    outline = upper + [
        (1.8, -40),
        (eye_x + eye_outer / 2, -49),
        (eye_x + eye_outer / 2, eye_y),
        s3d.arc(center=(eye_x, eye_y), r=eye_outer / 2, start=0, end=-180),
        (-10.61, -30),
    ]
    tail = s3d.extrude(name, s3d.poly(outline), tail_t, both=True)
    grip = s3d.extrude("grip", s3d.poly(upper + [(6.5, -11.6), (-12.35, -6)]), t, both=True)
    body = s3d.join(tail, grip)
    return eye_bore(body, eye_d, eye_x, eye_y)


def eye_bore(body, d, x, y):
    return s3d.hole(body, d, on=(x, y))


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def right_handle(name, width=25.14, length=119.93, thick=12, hole_d=8):
    eye_x = 5.61
    tail_profile = s3d.poly(
        [
            (eye_x - 5.25, -length / 2),
            (eye_x + 5.25, -length / 2),
            (eye_x + 4.8, -32),
            (eye_x + 7, -8),
            (eye_x - 8, -8),
            (eye_x - 6, -32),
        ]
    )
    tail = s3d.extrude("tail", tail_profile, 5.2, both=True)
    profile = s3d.poly(
        [
            (-8, -10),
            (-12, -5),
            (-12.57, 15),
            (-11, 30),
            (-8, 48),
            (-7, 55),
            (-4, 59.965),
            (4, 59.965),
            (7, 55),
            (8, 48),
            (10, 30),
            (12.57, 5),
            (12, -5),
            (8, -10),
        ]
    )
    grip = s3d.extrude("grip", profile, thick, both=True)
    body = s3d.join(grip, tail)
    s3d.hole(body, hole_d, on=(eye_x, -54.71))
    return body


def pivot_bracket(
    name,
    w=41.86,
    length=125.31,
    t=12,
    hole_d=3.9,
    neck=12,
    stem=16.22,
    end_w=24.5,
    ear_pitch=27.36,
    ear_y=-55.41,
    ear_d=14.5,
):
    tip = length / 2
    half_outline = s3d.poly(
        [
            (0, tip),
            (4.17, tip),
            s3d.arc(center=(4.17, tip - 2), r=2, start=90, end=45),
            (11.66, 55.98),
            s3d.arc(center=(10.25, 54.57), r=2, start=45, end=0),
            (neck / 2, 0),
            (stem / 2, -28),
            (stem / 2, ear_y - 5),
            (2.5, ear_y),
            (0, ear_y),
        ]
    )
    half = s3d.extrude(name, half_outline, t, both=True)
    arm = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    arm = add_fork(arm, ear_pitch, ear_y, ear_d, t, hole_d, stem)
    return arm


def add_fork(arm, pitch, y, d, t, hole_d, stem):
    cheek_profile = s3d.poly(
        [
            (stem / 2, y + 10),
            (pitch / 2 + d / 2 * 0.4, y + d / 2 * 0.92),
            s3d.arc(center=(pitch / 2, y), r=d / 2, start=66.4, end=-130),
            (stem / 2, y - 5),
        ]
    )
    cheek = s3d.at(s3d.extrude("cheek", cheek_profile, t / 4), z=t / 4)
    cheek = s3d.join(cheek, s3d.transform(s3d.copy(cheek), mirror="x"))
    arm = s3d.join(arm, cheek, s3d.transform(s3d.copy(cheek), mirror="z"))
    s3d.hole(arm, hole_d, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, y, t / 2))), csk=(7.3, 90))
    s3d.hole(arm, hole_d, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, y, -t / 2), normal=(0, 0, -1))), csk=(7.3, 90))
    return arm
