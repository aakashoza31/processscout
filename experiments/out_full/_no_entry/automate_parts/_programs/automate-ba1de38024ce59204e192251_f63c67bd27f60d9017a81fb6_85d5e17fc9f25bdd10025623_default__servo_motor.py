import math

import sand3d as s3d


def servo_motor_alone():
    b0 = servo_motor_body()
    return s3d.assembly("servo_motor_alone", b0)


def servo_motor_body():
    return s3d.group(
        "servo_motor_body",
        s3d.transform(servo_motor("servo_motor"), x=0, y=0, z=13.35, rx=0, ry=0, rz=0),
    )


def servo_motor(
    name,
    w=12.3,
    d=32.4,
    h=26.7,
    case_d=22.5,
    boss_d=12.19,
    boss_h=4.2,
    boss_y=5.1,
    rear_d=5.5,
    rear_y=-1.56,
    flange_t=2.5,
    flange_z=2.35,
    hole_pitch=27.7,
    hole_d=2.2,
    edge_r=0.4,
):
    top = h / 2 - boss_h
    case = s3d.at(s3d.extrude(name, s3d.rect(w, case_d, r=edge_r), h - boss_h), z=-h / 2)
    flange = s3d.at(s3d.extrude("mounting flange", s3d.rect(w, d), flange_t), z=flange_z)
    s3d.join(case, flange)
    add_boss(case, boss_d, boss_h, boss_y, top, edge_r)
    add_boss(case, rear_d, boss_h - edge_r, rear_y, top, edge_r)
    s3d.hole(case, 5, on=s3d.Frame((0, boss_y, h / 2)), depth=boss_h)
    mounting_slots(case, hole_d, hole_pitch, d, flange_z, flange_t)
    return case


def add_boss(case, diameter, height, y, z, radius):
    boss = s3d.at(s3d.cylinder("gear cover", diameter, height), y=y, z=z)
    s3d.fillet(boss, radius, edges="top")
    s3d.join(case, boss)


def mounting_slots(case, diameter, pitch, length, z, thickness):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, 0, z + thickness)))
    s3d.hole(case, diameter, on=frames, depth=thickness)
    slot = s3d.at(
        s3d.extrude("open slot", s3d.rect(diameter / 2, (length - pitch) / 2), thickness),
        y=(length + pitch) / 4,
        z=z,
    )
    other = s3d.transform(s3d.copy(slot), mirror="y")
    s3d.cut(case, slot, other)
