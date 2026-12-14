import math

import sand3d as s3d


def bottom_alone():
    b0 = bottom_body()
    return s3d.assembly("bottom_alone", b0)


def bottom_body():
    return s3d.group(
        "bottom_body",
        s3d.transform(bottom("bottom"), x=0, y=0, z=2.15, rx=0, ry=0, rz=0),
    )


def bottom(
    name,
    w=21.34,
    d=32.25,
    t=1.9,
    hinge_d=4.3,
    hinge_l=8.25,
    bore_d=2.03,
    hinge_y=14.11,
    corner_r=3.175,
    edge_r=0.25,
):
    leaf_depth = hinge_y + hinge_d / 2 - hinge_d - (-16)
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(w, leaf_depth, r=corner_r), t), y=-16 + leaf_depth / 2
    )
    hinge = hinge_knuckle(hinge_d, hinge_l, bore_d, hinge_y)
    return s3d.join(plate, hinge)


def hinge_knuckle(d, length, bore, y):
    knuckle = s3d.extrude("knuckle", s3d.circle(d), length, both=True)
    knuckle = s3d.hole(knuckle, bore)
    return s3d.at(knuckle, ry=90, y=y)
