import math

import sand3d as s3d


def ball_knob_alone():
    b0 = ball_knob_body()
    return s3d.assembly("ball_knob_alone", b0)


def ball_knob_body():
    return s3d.group(
        "ball_knob_body",
        s3d.transform(ball_knob("ball_knob"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def ball_knob(name, diameter=25.4):
    return s3d.at(s3d.sphere(name, diameter), z=-diameter / 2)
