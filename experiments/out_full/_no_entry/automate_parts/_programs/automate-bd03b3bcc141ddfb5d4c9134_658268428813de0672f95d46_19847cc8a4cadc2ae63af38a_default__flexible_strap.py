import math

import sand3d as s3d


def flexible_strap_alone():
    b0 = flexible_strap_body()
    return s3d.assembly("flexible_strap_alone", b0)


def flexible_strap_body():
    return s3d.group(
        "flexible_strap_body",
        s3d.transform(flexible_strap("flexible_strap"), x=0, y=0, z=1.68, rx=0, ry=0, rz=0),
    )


def flexible_strap(
    name,
    length=44.98,
    width=12.35,
    height=3.333,
    sheet_width=8.2,
    sheet_t=0.06,
    roll_d=1.6,
    tip_d=0.4,
):
    left = -length / 2
    right = length / 2 - roll_d / 2
    bottom = -height / 2 + sheet_t
    profile = s3d.poly(
        [
            (left + tip_d, height / 2 - tip_d),
            (-20.2, -0.57),
            (-14.2, bottom),
            (16.88, bottom),
            (right, -0.92),
            (right, -0.92 + sheet_t),
            (16.88, bottom + sheet_t),
            (-14.2, bottom + sheet_t),
            (-20.2, -0.57 + sheet_t),
            (left + tip_d, height / 2 - tip_d + sheet_t),
        ]
    )
    strap = s3d.at(s3d.extrude(name, profile, sheet_width, both=True), rx=90, y=-0.31)
    strap = strap_window(strap, -18.55, 5.5, 3.2, height)
    roll = end_roll("roll", roll_d, 10.4, right, -0.27, -0.12)
    tip = s3d.at(
        s3d.extrude("tip", s3d.rect(0.76, width, r=tip_d / 2), 0.76),
        x=left + 0.76 / 2,
        z=height / 2 - 0.76,
    )
    return s3d.join(strap, roll, tip)


def end_roll(name, diameter, span, x, y, z):
    return s3d.at(s3d.extrude(name, s3d.circle(diameter), span, both=True), rx=90, x=x, y=y, z=z)


def strap_window(ob, x, length, width, depth):
    return s3d.pocket(
        ob, s3d.rect(length, width), depth=depth * 2, on=s3d.Frame((x, -0.31, depth / 2))
    )
