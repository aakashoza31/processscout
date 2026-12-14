import math

import sand3d as s3d


def joystick_grip_alone():
    b0 = joystick_grip_body()
    return s3d.assembly("joystick_grip_alone", b0)


def joystick_grip_body():
    return s3d.group(
        "joystick_grip_body",
        s3d.transform(joystick_grip("joystick_grip"), x=0, y=0, z=13.04, rx=0, ry=0, rz=0),
    )


def joystick_grip(
    name,
    grip_d=24,
    shaft_d=3,
    shaft_l=11.59,
    ball_y=-5.5,
    axis_z=-1,
    shaft_y=12.2,
    ear_h=8,
    ear_d=5,
    ear_angle=30,
    ear_forward=1.5,
):
    ball = s3d.at(s3d.sphere(name, grip_d), y=ball_y, z=-grip_d / 2 + axis_z)
    shaft = rounded_shaft(name + "_shaft", shaft_d, shaft_l, shaft_y, axis_z)
    ear = pointed_ear(name + "_ear", grip_d, ear_h, ear_d, ear_angle, ball_y + ear_forward, axis_z)
    twin = s3d.transform(s3d.copy(ear), mirror="x")
    return s3d.join(ball, shaft, ear, twin)


def rounded_shaft(name, diameter, length, y, z):
    shaft = s3d.cylinder(name, diameter, length)
    shaft = s3d.fillet(shaft, diameter / 3, edges="top")
    return s3d.at(shaft, y=y - length / 2, z=z, rx=-90)


def pointed_ear(name, grip_d, height, diameter, angle, y, z):
    ear = s3d.cone(name, diameter, height)
    return s3d.at(
        ear,
        x=grip_d / 2 - height * math.sin(math.radians(angle)),
        y=y,
        z=z + grip_d / 2 + 2 - height * math.cos(math.radians(angle)),
        ry=angle,
    )
