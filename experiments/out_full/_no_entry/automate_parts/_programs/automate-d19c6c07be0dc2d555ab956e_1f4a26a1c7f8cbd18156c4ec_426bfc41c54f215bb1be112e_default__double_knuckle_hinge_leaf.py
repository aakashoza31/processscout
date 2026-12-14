import math

import sand3d as s3d


def double_knuckle_hinge_leaf_alone():
    b0 = double_knuckle_hinge_leaf_body()
    return s3d.assembly("double_knuckle_hinge_leaf_alone", b0)


def double_knuckle_hinge_leaf_body():
    return s3d.group(
        "double_knuckle_hinge_leaf_body",
        s3d.transform(
            double_knuckle_hinge_leaf("double_knuckle_hinge_leaf"), x=0, y=0, z=3, rx=0, ry=0, rz=0
        ),
    )


def double_knuckle_hinge_leaf(
    name,
    width=48,
    length=100,
    thickness=2,
    barrel_d=6,
    barrel_length=32.5,
    barrel_pitch=67.5,
    leaf_edge=13.17,
):
    radius = barrel_d / 2
    axis_x = width / 2 - radius
    plate_width = width / 2 + leaf_edge
    plate = s3d.extrude(name, s3d.rect(plate_width, length), thickness, both=True)
    plate = s3d.transform(plate, x=(leaf_edge - width / 2) / 2, z=-radius + thickness / 2)
    tab_width = axis_x - leaf_edge
    tab = s3d.extrude("tab", s3d.rect(tab_width, barrel_length), thickness, both=True)
    tab = s3d.transform(
        tab, x=(axis_x + leaf_edge) / 2, y=-barrel_pitch / 2, z=-radius + thickness / 2
    )
    barrel = s3d.extrude("hinge_barrel", s3d.circle(barrel_d), barrel_length, both=True)
    barrel = s3d.transform(barrel, x=axis_x, rx=90, y=-barrel_pitch / 2)
    half = s3d.join(tab, barrel)
    other_half = s3d.transform(s3d.copy(half), mirror="y")
    return s3d.join(plate, half, other_half)
