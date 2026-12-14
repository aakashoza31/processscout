import math

import sand3d as s3d


def joint_yoke_alone():
    b0 = joint_yoke_body()
    return s3d.assembly("joint_yoke_alone", b0)


def joint_yoke_body():
    return s3d.group(
        "joint_yoke_body",
        s3d.transform(joint_yoke("joint_yoke"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def joint_yoke(
    name,
    w=101.6,
    d=63.5,
    t=19.05,
    bore=12.7,
    opening=25.4,
    neck=25.4,
    pin_pitch=82.55,
    corner=5,
    edge_bevel=1.27,
):
    end_x = w / 2
    inner_x = neck / 2
    half_open = opening / 2
    outline = s3d.poly(
        [
            (-end_x, -d / 2),
            (end_x, -d / 2),
            (end_x, -half_open),
            (inner_x, -half_open),
            (inner_x, half_open),
            (end_x, half_open),
            (end_x, d / 2),
            (-end_x, d / 2),
            (-end_x, half_open),
            (-inner_x, half_open),
            (-inner_x, -half_open),
            (-end_x, -half_open),
        ],
        fillet=corner,
    )
    body = s3d.extrude(name, outline, t, both=True)
    pins = s3d.grid(2, 1, pin_pitch).turn(rx=90)
    s3d.hole(body, bore, on=pins)
    s3d.chamfer(body, edge_bevel, edges="top bottom")
    return body
