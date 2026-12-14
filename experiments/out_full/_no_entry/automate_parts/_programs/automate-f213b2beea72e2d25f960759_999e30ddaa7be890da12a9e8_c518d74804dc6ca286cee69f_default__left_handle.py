import math

import sand3d as s3d


def left_handle_alone():
    b0 = left_handle_body()
    return s3d.assembly("left_handle_alone", b0)


def left_handle_body():
    return s3d.group(
        "left_handle_body",
        s3d.transform(left_handle("left_handle"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def left_handle(
    name,
    w=25.14,
    length=119.93,
    t=12,
    tail_t=5.2,
    eye_d=8,
    eye_outer=10.5,
    tip_d=14.23,
    eye_x=-5.61,
    eye_y=-54.71,
    tip_x=-0.34,
    tip_y=52.85,
    shoulder_x=7.57,
    shoulder_y=2.83,
):
    r = tip_d / 2
    upper = [
        (-w / 2, -2.6),
        (-7.43, 53.5),
        s3d.arc(center=(tip_x, tip_y), r=r, start=175, end=5),
        (w / 2, shoulder_y),
        s3d.arc(center=(shoulder_x, shoulder_y), r=5, start=0, end=-60),
        (7.76, -6.81),
    ]
    outline = upper + [
        (1.8, -40),
        (eye_x + eye_outer / 2, -49),
        (eye_x + eye_outer / 2, eye_y),
        s3d.arc(center=(eye_x, eye_y), r=eye_outer / 2, start=0, end=-180),
        (-10.61, -30),
    ]
    tail = s3d.extrude(name, s3d.poly(outline), tail_t, both=True)
    grip = s3d.extrude("grip", s3d.poly(upper + [(6.5, -11.6), (-12.35, -6)]), t, both=True)
    body = s3d.join(tail, grip)
    return eye_bore(body, eye_d, eye_x, eye_y)


def eye_bore(body, d, x, y):
    return s3d.hole(body, d, on=(x, y))
