import math

import sand3d as s3d


def right_handle_alone():
    b0 = right_handle_body()
    return s3d.assembly("right_handle_alone", b0)


def right_handle_body():
    return s3d.group(
        "right_handle_body",
        s3d.transform(right_handle("right_handle"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def right_handle(name, width=25.14, length=119.93, thick=12, hole_d=8):
    eye_x = 5.61
    tail_profile = s3d.poly(
        [
            (eye_x - 5.25, -length / 2),
            (eye_x + 5.25, -length / 2),
            (eye_x + 4.8, -32),
            (eye_x + 7, -8),
            (eye_x - 8, -8),
            (eye_x - 6, -32),
        ]
    )
    tail = s3d.extrude("tail", tail_profile, 5.2, both=True)
    profile = s3d.poly(
        [
            (-8, -10),
            (-12, -5),
            (-12.57, 15),
            (-11, 30),
            (-8, 48),
            (-7, 55),
            (-4, 59.965),
            (4, 59.965),
            (7, 55),
            (8, 48),
            (10, 30),
            (12.57, 5),
            (12, -5),
            (8, -10),
        ]
    )
    grip = s3d.extrude("grip", profile, thick, both=True)
    body = s3d.join(grip, tail)
    s3d.hole(body, hole_d, on=(eye_x, -54.71))
    return body
