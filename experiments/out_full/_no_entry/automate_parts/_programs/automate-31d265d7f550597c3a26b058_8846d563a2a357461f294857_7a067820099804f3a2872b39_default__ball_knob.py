import math

import sand3d as s3d


def ball_knob_alone():
    b0 = ball_knob_body()
    return s3d.assembly("ball_knob_alone", b0)


def ball_knob_body():
    return s3d.group(
        "ball_knob_body",
        s3d.transform(ball_knob("ball_knob"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def ball_knob(name, d=60, stem_d=20, tip_d=10, mid_d=17.27):
    ball = s3d.at(s3d.sphere(name + "_ball", d), z=-d / 6)
    stem = s3d.revolve(
        name,
        [
            (0, -50),
            (tip_d / 2, -50),
            (tip_d / 2, -49),
            (tip_d / 2 + 1, -48),
            (mid_d / 2, -48),
            (mid_d / 2, -45),
            (stem_d / 2, -40),
            (stem_d / 2, -20),
            (11.895, -17),
            (18.03, -4),
            (0, -4),
        ],
    )
    return s3d.join(stem, ball)
