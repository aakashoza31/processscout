import math

import sand3d as s3d


def handle_grip_alone():
    b0 = handle_grip_body()
    return s3d.assembly("handle_grip_alone", b0)


def handle_grip_body():
    return s3d.group(
        "handle_grip_body",
        s3d.transform(handle_grip("handle_grip"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def handle_grip(
    name,
    width=11.23,
    length=27,
    height=12,
    bore_d=4.5,
    handle_d=10,
    handle_length=15,
    boss_d=9.5,
    boss_length=2.33,
):
    head_x = height / 2 - width / 2
    head_y = -length / 2 + height / 2
    neck_length = length - height - handle_length + height / 2
    head = rounded_lug(name, height, neck_length, head_x, head_y)
    boss = s3d.extrude("boss", s3d.circle(boss_d), boss_length, both=True)
    boss = s3d.at(boss, x=-width / 2 + boss_length / 2, y=head_y, ry=90)
    grip = s3d.extrude("grip", s3d.circle(handle_d), handle_length, both=True)
    grip = s3d.at(grip, x=width / 2 - handle_d / 2, y=(length - handle_length) / 2, rx=90)
    head = s3d.join(head, boss, grip)
    return cross_bore(head, bore_d, head_y, width)


def rounded_lug(name, diameter, neck_length, x, y):
    ball = s3d.at(s3d.sphere(name, diameter), x=x, y=y, z=-diameter / 2)
    neck = s3d.extrude("neck", s3d.circle(diameter), neck_length, both=True)
    neck = s3d.at(neck, x=x, y=y + neck_length / 2, rx=90)
    head = s3d.join(ball, neck)
    return s3d.split(head, s3d.Frame((x, 0, 0), normal=(-1, 0, 0)))


def cross_bore(ob, diameter, y, width):
    return s3d.hole(ob, diameter, on=s3d.Frame((-width / 2, y, 0), normal=(-1, 0, 0)))
