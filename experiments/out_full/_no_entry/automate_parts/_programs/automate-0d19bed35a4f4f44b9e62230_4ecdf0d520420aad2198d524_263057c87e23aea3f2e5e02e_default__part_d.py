import math

import sand3d as s3d


def part_d_alone():
    b0 = part_d_body()
    return s3d.assembly("part_d_alone", b0)


def part_d_body():
    return s3d.group(
        "part_d_body",
        s3d.transform(part_d("part_d"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def part_d(
    name,
    w=188.54,
    d=149.89,
    t=20,
    bore_d=7.5,
    inner_left=-53.36,
    inner_right=66.78,
    bridge_y=25.05,
    pin_y=-64.95,
):
    left_tip = (inner_left, -d / 2)
    outline = s3d.poly(
        [
            left_tip,
            s3d.spline(
                [
                    left_tip,
                    (-78, -20),
                    (-89, 18),
                    (-88, 39),
                    (-73, 55),
                    (-35, 64),
                    (15, 70.73),
                    (48, 67),
                    (76, 54),
                    (88, 38),
                    (91, 8),
                    (92.63, -27),
                    (86.78, -55),
                ]
            ),
            (inner_right + t, pin_y),
            (inner_right, pin_y),
            (inner_right, bridge_y),
            (inner_left, bridge_y),
        ]
    )
    part = s3d.extrude(name, outline, t, both=True)
    pin = s3d.at(
        s3d.extrude("pin", s3d.circle(t), t, both=True), x=inner_right + t / 2, y=pin_y, ry=90
    )
    s3d.join(part, pin)
    pin_bore(part, bore_d, inner_right, pin_y)
    return part


def pin_bore(part, diameter, x, y):
    s3d.hole(part, diameter, on=s3d.Frame((x, y, 0), normal=(1, 0, 0)))
