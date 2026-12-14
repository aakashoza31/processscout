import math

import sand3d as s3d


def servo_motor_housing_alone():
    b0 = servo_motor_housing_body()
    return s3d.assembly("servo_motor_housing_alone", b0)


def servo_motor_housing_body():
    return s3d.group(
        "servo_motor_housing_body",
        s3d.transform(
            servo_motor_housing("servo_motor_housing"), x=0, y=0, z=6.29, rx=0, ry=0, rz=0
        ),
    )


def servo_motor_housing(
    name,
    w=36.67,
    d=27,
    h=12.59,
    case_w=23.03,
    ear_w=4.64,
    ear_t=2.32,
    boss_l=4.28,
    big_d=11.45,
    small_d=5.7,
    pin_l=8,
    pin_d=1,
    pin_pitch=1.05,
):
    cx = 2.18
    front = d / 2 - boss_l
    back = -d / 2
    ear_y = 4
    body = s3d.at(
        s3d.extrude(name, s3d.rect(case_w, front - back), h, both=True), x=cx, y=(front + back) / 2
    )
    body = mounting_ears(body, cx, case_w, ear_w, ear_t, ear_y, h)
    boss = s3d.at(s3d.cylinder("boss", big_d, boss_l), x=-3.61, y=d / 2, rx=90)
    small = s3d.at(s3d.cylinder("small_boss", small_d, boss_l), x=2.76, y=d / 2, rx=90)
    s3d.join(body, boss, small)
    s3d.hole(body, 4.7, depth=2.05, on=s3d.Frame((-3.61, d / 2, 0), normal=(0, 1, 0)))
    rear_holes(body, cx, back, case_w, h, 2)
    leads = s3d.at(
        s3d.cylinder("lead", pin_d, pin_l + pin_d),
        on=s3d.grid(
            3,
            1,
            pin_pitch,
            on=s3d.Frame(
                (cx - case_w / 2 - pin_l - pin_d, -8.7, 0), normal=(1, 0, 0), up=(0, -1, 0)
            ),
        ),
    )
    s3d.join(body, leads)
    return body


def mounting_ears(body, cx, case_w, width, thickness, y, height):
    ear = s3d.at(
        s3d.extrude("ear", s3d.rect(width, thickness), height, both=True),
        x=case_w / 2 + width / 2,
        y=y,
    )
    other = s3d.transform(s3d.copy(ear), mirror="x")
    s3d.transform(ear, x=cx)
    s3d.transform(other, x=cx)
    s3d.join(body, ear, other)
    s3d.hole(
        body,
        1.95,
        depth=thickness,
        on=s3d.grid(
            2, 1, case_w + width, on=s3d.Frame((cx, y + thickness / 2, 0), normal=(0, 1, 0))
        ),
    )
    return body


def rear_holes(body, cx, back, width, height, diameter):
    s3d.hole(
        body,
        diameter,
        depth=1,
        on=s3d.grid(
            2,
            2,
            width - diameter,
            height - diameter,
            on=s3d.Frame((cx, back, 0), normal=(0, -1, 0)),
        ),
    )
