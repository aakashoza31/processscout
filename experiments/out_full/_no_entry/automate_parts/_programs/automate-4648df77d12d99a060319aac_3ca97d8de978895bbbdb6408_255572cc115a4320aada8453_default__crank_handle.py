import math

import sand3d as s3d


def crank_handle_alone():
    b0 = crank_handle_body()
    return s3d.assembly("crank_handle_alone", b0)


def crank_handle_body():
    return s3d.group(
        "crank_handle_body",
        s3d.transform(crank_handle("crank_handle"), x=0, y=0, z=8.15, rx=0, ry=0, rz=0),
    )


def crank_handle(name, length=51.65, shaft_d=7.87, shaft_l=20.17, grip_d=16.3):
    start = -length / 2 + shaft_l
    grip_l = length - shaft_l
    shaft = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True),
        ry=90,
        x=-length / 2 + shaft_l / 2,
    )
    grip = bowed_grip("grip", grip_l, shaft_d, grip_d)
    grip = s3d.at(grip, ry=90, x=start)
    return s3d.join(shaft, grip)


def bowed_grip(name, length, end_d, max_d):
    outline = s3d.poly(
        [
            (0, 0),
            (end_d / 2, 0),
            s3d.arc(through=(max_d / 2, length / 2), to=(end_d / 2, length)),
            (0, length),
        ]
    )
    return s3d.revolve(name, outline)
