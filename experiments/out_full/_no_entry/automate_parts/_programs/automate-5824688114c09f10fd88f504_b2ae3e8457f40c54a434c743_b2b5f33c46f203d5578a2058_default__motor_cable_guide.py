import math

import sand3d as s3d


def motor_cable_guide_alone():
    b0 = motor_cable_guide_body()
    return s3d.assembly("motor_cable_guide_alone", b0)


def motor_cable_guide_body():
    return s3d.group(
        "motor_cable_guide_body",
        s3d.transform(motor_cable_guide("motor_cable_guide"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def motor_cable_guide(name, w=63, d=25, h=40, t=5, bend_r=10, hole_d=5.25):
    cx = w / 2 - bend_r
    cy = -d / 2 + bend_r
    outline = s3d.poly(
        [
            (-w / 2, -d / 2),
            (cx, -d / 2),
            s3d.arc(center=(cx, cy), r=bend_r, start=270, end=360),
            (w / 2, d / 2),
            (w / 2 - t, d / 2),
            (cx + bend_r - t, cy),
            s3d.arc(center=(cx, cy), r=bend_r - t, start=0, end=-90),
            (-w / 2, -d / 2 + t),
        ]
    )
    ob = s3d.extrude(name, outline, h, both=True)
    mounting_holes(ob, hole_d, -w / 2 + bend_r, -d / 2, h / 2)
    return ob


def mounting_holes(ob, diameter, x, y, pitch):
    wall = s3d.Frame(origin=(x, y, 0), normal=(0, -1, 0), up=(0, 0, 1))
    return s3d.hole(ob, diameter, on=s3d.grid(1, 2, 0, pitch, on=wall))
