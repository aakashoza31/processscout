import math

import sand3d as s3d


def ball_knob_alone():
    b0 = ball_knob_body()
    return s3d.assembly("ball_knob_alone", b0)


def ball_knob_body():
    return s3d.group(
        "ball_knob_body",
        s3d.transform(ball_knob("ball_knob"), x=0, y=0, z=14.95, rx=0, ry=0, rz=0),
    )


def ball_knob(name, diameter=30, bore_d=3.5, bore_length=14.9):
    ball = s3d.at(s3d.sphere(name, diameter), z=-diameter / 2 - 0.05)
    bore_frame = s3d.Frame((0, 0, -diameter / 2 - 0.05), normal=(0, 0, -1))
    s3d.hole(ball, bore_d, depth=bore_length, on=bore_frame)
    return ball
