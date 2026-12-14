import math

import sand3d as s3d


def rear_wing_alone():
    b0 = rear_wing_body()
    return s3d.assembly("rear_wing_alone", b0)


def rear_wing_body():
    return s3d.group(
        "rear_wing_body",
        s3d.transform(rear_wing("rear_wing"), x=0, y=0, z=7.87, rx=0, ry=0, rz=0),
    )


def rear_wing(
    name,
    w=28,
    length=65,
    outer_d=27,
    groove_d=23.07,
    wing_t=5,
    wing_span=15.67,
    zc=7.87,
    wing_z=1.03,
    wing_x=-0.615,
):
    profile = s3d.poly(
        [
            (-outer_d / 2, 0),
            s3d.arc(center=(0, 0), r=outer_d / 2, start=180, end=360),
            (groove_d / 2, 0),
            s3d.arc(center=(0, 0), r=groove_d / 2, start=360, end=180),
        ]
    )
    saddle = s3d.extrude(
        name, profile, w, on=s3d.Frame((-w / 2, 0, zc), normal=(1, 0, 0), up=(0, 0, 1))
    )
    wing = s3d.extrude("wing", s3d.slot(wing_span + wing_t, wing_t), length, both=True)
    wing = s3d.at(wing, rx=90, x=wing_x, z=wing_z)
    saddle = s3d.join(saddle, wing)
    saddle = saddle_groove(saddle, groove_d, w, zc)
    return saddle


def saddle_groove(ob, diameter, width, height):
    return s3d.hole(ob, diameter, on=s3d.Frame((width / 2, 0, height), normal=(1, 0, 0)))
