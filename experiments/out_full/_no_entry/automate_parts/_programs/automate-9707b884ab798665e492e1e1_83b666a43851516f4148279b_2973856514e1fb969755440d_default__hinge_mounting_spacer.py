import math

import sand3d as s3d


def hinge_mounting_spacer_alone():
    b0 = hinge_mounting_spacer_body()
    return s3d.assembly("hinge_mounting_spacer_alone", b0)


def hinge_mounting_spacer_body():
    return s3d.group(
        "hinge_mounting_spacer_body",
        s3d.transform(
            hinge_mounting_spacer("hinge_mounting_spacer"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0
        ),
    )


def hinge_mounting_spacer(
    name, w=16.3, length=30, t=6.35, hole_d=4.5, end_r=5, bow=0.72, hole_x=-0.15, hole_pitch=14
):
    left = -w / 2
    cx = left + bow + end_r
    cy = length / 2 - end_r
    outline = s3d.poly(
        [
            (w / 2, -length / 2),
            (w / 2, length / 2),
            (cx, length / 2),
            s3d.arc(center=(cx, cy), r=end_r, start=90, end=180),
            s3d.spline([(left + bow, cy), (left, 0), (left + bow, -cy)]),
            s3d.arc(center=(cx, -cy), r=end_r, start=180, end=270),
            (w / 2, -length / 2),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    return mounting_holes(plate, hole_d, hole_x, hole_pitch)


def mounting_holes(plate, diameter, x, pitch):
    return s3d.hole(plate, diameter, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, 0, 0))))
