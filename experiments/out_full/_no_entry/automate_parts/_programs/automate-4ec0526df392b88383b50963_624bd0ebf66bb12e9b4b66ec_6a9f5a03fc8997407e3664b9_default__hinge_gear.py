import math

import sand3d as s3d


def hinge_gear_alone():
    b0 = hinge_gear_body()
    return s3d.assembly("hinge_gear_alone", b0)


def hinge_gear_body():
    return s3d.group(
        "hinge_gear_body",
        s3d.transform(hinge_gear("hinge_gear"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def hinge_gear(
    name,
    diameter=7.5,
    thickness=4,
    bore=2.5,
    teeth=12,
    root_d=4.5,
    tooth_width=0.8,
    tip_length=0.55,
):
    base = s3d.extrude(name, s3d.circle(root_d), thickness, both=True)
    add_teeth(base, diameter / 2, root_d / 2, tooth_width, tip_length, thickness, teeth)
    s3d.hole(base, bore)
    return base


def add_teeth(base, tip, root, width, point_length, thickness, count):
    tooth = s3d.extrude(
        "tooth",
        s3d.poly(
            [
                (root / 2, -width / 2),
                (tip - point_length, -width / 2),
                (tip, 0),
                (tip - point_length, width / 2),
                (root / 2, width / 2),
            ]
        ),
        thickness,
        both=True,
    )
    s3d.join(base, s3d.at(tooth, on=s3d.ring(count, 0)))
