import math

import sand3d as s3d


def servo_motor_alone():
    b0 = servo_motor_body()
    return s3d.assembly("servo_motor_alone", b0)


def servo_motor_body():
    return s3d.group(
        "servo_motor_body",
        s3d.transform(servo_motor("servo_motor"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def servo_motor(
    name,
    w=52.6,
    d=45,
    h=20,
    case_w=40.5,
    case_d=39,
    ear_t=2,
    bore_d=4,
    boss_d=13,
    shaft_d=6,
    shaft_l=4,
    shaft_x=-9.8,
    hole_pitch=48,
    tab_d=5.5,
    tab_h=9,
):
    front = -d / 2 + shaft_l + ear_t
    left = -20.3
    right = left + case_w
    ear_y = -6.5
    body = s3d.at(
        s3d.extrude(name, s3d.rect(case_w, case_d), h, both=True),
        x=(left + right) / 2,
        y=front + case_d / 2,
    )
    ears = s3d.at(s3d.extrude("mounting flange", s3d.rect(w, ear_t), h, both=True), y=ear_y)
    body = s3d.join(body, ears)
    body = mounting_holes(body, bore_d, hole_pitch, ear_y, ear_t, h)
    tab = s3d.at(
        s3d.extrude("cable tab", s3d.rect(left + w / 2, tab_d), tab_h, both=True),
        x=(-w / 2 + left) / 2,
        y=13.65 + tab_d / 2,
    )
    boss = s3d.at(
        s3d.extrude("output boss", s3d.circle(boss_d), ear_t, both=True),
        x=shaft_x,
        y=front - ear_t / 2,
        rx=90,
    )
    shaft = s3d.at(
        s3d.extrude("output shaft", s3d.circle(shaft_d), shaft_l, both=True),
        x=shaft_x,
        y=front - ear_t - shaft_l / 2,
        rx=90,
    )
    return s3d.join(body, tab, boss, shaft)


def mounting_holes(body, diameter, pitch, y, thickness, height):
    face = s3d.Frame((0.2, y - thickness / 2, 0), normal=(0, -1, 0))
    return s3d.hole(body, diameter, depth=thickness, on=s3d.grid(2, 2, pitch, height / 2, on=face))
