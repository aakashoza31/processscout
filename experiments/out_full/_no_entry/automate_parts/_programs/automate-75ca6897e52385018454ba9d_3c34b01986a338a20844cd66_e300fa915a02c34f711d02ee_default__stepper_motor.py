import math

import sand3d as s3d


def stepper_motor_alone():
    b0 = stepper_motor_body()
    return s3d.assembly("stepper_motor_alone", b0)


def stepper_motor_body():
    return s3d.group(
        "stepper_motor_body",
        s3d.transform(stepper_motor("stepper_motor"), x=0, y=0, z=31, rx=0, ry=0, rz=0),
    )


def stepper_motor(
    name,
    width=42,
    height=62,
    bore_d=3,
    boss_d=22,
    shaft_d=5,
    corner=5,
    boss_h=2,
    shaft_h=22,
    bore_depth=25,
    bore_radius=21.92,
):
    body_h = height - boss_h - shaft_h
    top = height / 2 - shaft_h - boss_h
    motor = s3d.at(
        s3d.extrude(name, s3d.rect(width, width, chamfer=corner), body_h, both=True),
        z=top - body_h / 2,
    )
    mounting_bores(motor, bore_d, bore_depth, bore_radius, top)
    boss = s3d.at(
        s3d.extrude("shaft_boss", s3d.circle(boss_d), boss_h, both=True), z=top + boss_h / 2
    )
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_h, both=True), z=top + boss_h + shaft_h / 2
    )
    return s3d.join(motor, boss, shaft)


def mounting_bores(part, diameter, depth, radius, top):
    return s3d.hole(part, diameter, depth=depth, on=s3d.ring(4, radius, start=45).move(z=top))
