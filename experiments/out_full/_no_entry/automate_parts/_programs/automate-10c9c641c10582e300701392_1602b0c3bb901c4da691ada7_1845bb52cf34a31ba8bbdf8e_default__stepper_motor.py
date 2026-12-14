import math

import sand3d as s3d


def stepper_motor_alone():
    b0 = stepper_motor_body()
    return s3d.assembly("stepper_motor_alone", b0)


def stepper_motor_body():
    return s3d.group(
        "stepper_motor_body",
        s3d.transform(stepper_motor("stepper_motor"), x=0, y=0, z=36, rx=0, ry=0, rz=0),
    )


def stepper_motor(name, w=42.42, d=42.42, h=72):
    corner = w / 6
    profile = s3d.rect(w, d, chamfer=corner)
    case_h = h - 24
    case = s3d.at(s3d.extrude(name, profile, case_h, both=True), z=-12)
    s3d.hole(case, 3, depth=6, on=s3d.grid(2, 2, 31, 31).move(z=9))
    boss = s3d.at(s3d.cylinder("boss", 22, 2), z=12)
    shaft = s3d.at(s3d.cylinder("shaft", 5, 22), z=14)
    s3d.join(case, boss, shaft)
    return case
