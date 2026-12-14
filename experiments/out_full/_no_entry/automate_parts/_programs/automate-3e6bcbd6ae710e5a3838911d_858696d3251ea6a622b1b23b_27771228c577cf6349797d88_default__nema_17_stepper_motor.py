import math

import sand3d as s3d


def nema_17_stepper_motor_alone():
    b0 = nema_17_stepper_motor_body()
    return s3d.assembly("nema_17_stepper_motor_alone", b0)


def nema_17_stepper_motor_body():
    return s3d.group(
        "nema_17_stepper_motor_body",
        s3d.transform(
            nema_17_stepper_motor("nema_17_stepper_motor"), x=0, y=0, z=21.21, rx=0, ry=0, rz=0
        ),
    )


def nema_17_stepper_motor(
    name,
    width=42.42,
    length=72,
    cap_depth=8.75,
    body_depth=30.5,
    cap_d=53,
    body_d=50,
    inset=0.1,
    boss_d=22,
    boss_depth=2,
    shaft_d=5,
    shaft_length=22,
    hole_d=3,
    hole_pitch=31,
    hole_depth=6,
    flat_z=2,
    flat_length=15,
):
    front_y = -length / 2 + shaft_length + boss_depth
    front = rounded_motor_section(name, width, cap_d, cap_depth, front_y + cap_depth / 2)
    body = rounded_motor_section(
        "laminations", width - 2 * inset, body_d, body_depth, front_y + cap_depth + body_depth / 2
    )
    rear = rounded_motor_section("rear_cap", width, cap_d, cap_depth, length / 2 - cap_depth / 2)
    mounting_holes(front, hole_d, hole_pitch, hole_depth, front_y)
    boss = s3d.at(
        s3d.extrude("bearing", s3d.circle(boss_d), boss_depth, both=True),
        rx=90,
        y=front_y - boss_depth / 2,
    )
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True),
        rx=90,
        y=-length / 2 + shaft_length / 2,
    )
    shaft_flat(shaft, shaft_d, flat_z, flat_length, -length / 2)
    return s3d.join(front, body, rear, boss, shaft)


def rounded_motor_section(name, width, diameter, depth, y):
    block = s3d.extrude(name, s3d.rect(width, width), depth, both=True)
    round_limit = s3d.extrude("corner_radius", s3d.circle(diameter), depth, both=True)
    block = s3d.intersect(block, round_limit)
    return s3d.at(block, rx=90, y=y)


def mounting_holes(ob, diameter, pitch, depth, y):
    frame = s3d.Frame((0, y, 0), normal=(0, -1, 0))
    return s3d.hole(ob, diameter, depth=depth, on=s3d.grid(2, 2, pitch, pitch, on=frame))


def shaft_flat(ob, diameter, height, length, y):
    tool = s3d.at(s3d.box("flat", diameter, length, diameter), y=y + length / 2, z=height)
    return s3d.cut(ob, tool)
