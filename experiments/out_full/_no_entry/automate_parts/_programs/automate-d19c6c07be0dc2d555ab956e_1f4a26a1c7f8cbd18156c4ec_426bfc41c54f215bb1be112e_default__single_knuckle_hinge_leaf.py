import math

import sand3d as s3d


def single_knuckle_hinge_leaf_alone():
    b0 = single_knuckle_hinge_leaf_body()
    return s3d.assembly("single_knuckle_hinge_leaf_alone", b0)


def single_knuckle_hinge_leaf_body():
    return s3d.group(
        "single_knuckle_hinge_leaf_body",
        s3d.transform(
            single_knuckle_hinge_leaf("single_knuckle_hinge_leaf"), x=0, y=0, z=3, rx=0, ry=0, rz=0
        ),
    )


def single_knuckle_hinge_leaf(
    name, w=48, length=100, thickness=2, barrel_d=6, barrel_l=40, edge=13.17
):
    axis_x = (w - barrel_d) / 2
    profile = s3d.poly(
        [
            (-w / 2, -length / 2),
            (edge, -length / 2),
            (edge, -barrel_l / 2),
            (axis_x, -barrel_l / 2),
            (axis_x, barrel_l / 2),
            (edge, barrel_l / 2),
            (edge, length / 2),
            (-w / 2, length / 2),
        ]
    )
    plate = s3d.at(s3d.extrude(name, profile, thickness, both=True), z=-(barrel_d - thickness) / 2)
    barrel = s3d.transform(
        s3d.extrude(name + "_knuckle", s3d.circle(barrel_d), barrel_l, both=True), x=axis_x, rx=90
    )
    return s3d.join(plate, barrel)
