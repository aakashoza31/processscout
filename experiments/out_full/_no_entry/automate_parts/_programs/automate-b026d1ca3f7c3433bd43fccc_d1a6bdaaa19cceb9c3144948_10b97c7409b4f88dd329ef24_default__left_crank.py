import math

import sand3d as s3d


def left_crank_alone():
    b0 = left_crank_body()
    return s3d.assembly("left_crank_alone", b0)


def left_crank_body():
    return s3d.group(
        "left_crank_body",
        s3d.transform(left_crank("left_crank"), x=0, y=0, z=24.91, rx=0, ry=0, rz=0),
    )


def left_crank(name, thickness=8, width=31.81, height=49.81, plate_t=3, corner_d=10):
    r = corner_d / 2
    y0 = -width / 2 + r
    z0 = -height / 2 + r
    top = z0 + 30
    stem = y0 + r
    right = y0 + 17
    outline = s3d.poly(
        [
            (y0, z0 - r),
            (right - r, z0 - r),
            s3d.arc(center=(right - r, z0), r=r, start=270, end=360),
            (right, top - r),
            (right + 1, top - r),
            s3d.arc(center=(right + 1, top), r=r, start=270, end=450),
            (stem + r, top + r),
            s3d.arc(center=(stem + r, top), r=r, start=90, end=180),
            (stem, z0 + 15),
            s3d.arc(center=(y0, z0 + 15), r=r, start=0, end=-90),
            s3d.arc(center=(y0, z0 + r), r=r, start=90, end=180),
            (y0 - r, z0),
            s3d.arc(center=(y0, z0), r=r, start=180, end=270),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, plate_t), rx=90, rz=90, x=-thickness / 2)
    pin = crank_pin(plate_t, corner_d / 5, right + 2, top + 0.5, -thickness / 2 + plate_t)
    paddle = crank_paddle(plate_t, right, top, thickness / 2 - 2)
    return s3d.join(plate, pin, paddle)


def crank_pin(length, diameter, y, z, x):
    return s3d.at(s3d.extrude("pin", s3d.circle(diameter), length), ry=90, x=x, y=y, z=z)


def crank_paddle(t, y, z, x):
    outline = s3d.spline(
        [
            (y, z),
            (y + 1, z + 7),
            (y + 4, z + 14),
            (y + 6, z + 15),
            (y + 9, z + 11),
            (y + 9, z + 6),
            (y + 6, z + 1),
        ],
        closed=True,
    )
    return s3d.at(s3d.extrude("paddle", outline, t - 1), rx=90, rz=90, x=x)
