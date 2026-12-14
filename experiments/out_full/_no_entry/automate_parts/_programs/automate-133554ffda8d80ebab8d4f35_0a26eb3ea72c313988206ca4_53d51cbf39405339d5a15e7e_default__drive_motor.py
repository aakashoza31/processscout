import math

import sand3d as s3d


def drive_motor_alone():
    b0 = drive_motor_body()
    return s3d.assembly("drive_motor_alone", b0)


def drive_motor_body():
    return s3d.group(
        "drive_motor_body",
        s3d.transform(drive_motor("drive_motor"), x=0, y=0, z=12, rx=0, ry=0, rz=0),
    )


def drive_motor(name, length=83, diameter=24, pin_d=3, boss_d=14):
    body_len = length - 29
    boss_len = 5
    pin_len = 24
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), body_len, both=True), rx=90, y=9.5)
    boss = s3d.at(s3d.extrude("boss", s3d.circle(boss_d), boss_len, both=True), rx=90, y=39)
    pin = s3d.at(s3d.extrude("rear_pin", s3d.circle(pin_d), pin_len, both=True), rx=90, y=-29.5)
    s3d.hole(boss, pin_d, on=s3d.bbox(boss, "+Y"), depth=boss_len)
    s3d.join(body, boss, pin)
    return body
