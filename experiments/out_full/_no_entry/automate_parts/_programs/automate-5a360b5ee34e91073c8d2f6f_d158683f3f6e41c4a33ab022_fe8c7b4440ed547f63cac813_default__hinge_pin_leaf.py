import math

import sand3d as s3d


def hinge_pin_leaf_alone():
    b0 = hinge_pin_leaf_body()
    return s3d.assembly("hinge_pin_leaf_alone", b0)


def hinge_pin_leaf_body():
    return s3d.group(
        "hinge_pin_leaf_body",
        s3d.transform(hinge_pin_leaf("hinge_pin_leaf"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def hinge_pin_leaf(
    name, w=36, d=50, t=2, knuckle_d=12, pin_d=8, pitch=20, root_x=-5, hole_d=7, hole_pitch=24
):
    axis_x = -w / 2 + knuckle_d / 2
    leaf = s3d.at(
        s3d.extrude(name, s3d.rect(w / 2 - root_x, d), t, both=True),
        x=(w / 2 + root_x) / 2,
        z=-(knuckle_d - t) / 2,
    )
    tabs = s3d.at(
        s3d.extrude("roots", s3d.rect(root_x - axis_x, pitch / 2), t, both=True),
        on=s3d.grid(1, 3, 0, pitch),
        x=(axis_x + root_x) / 2,
        z=-(knuckle_d - t) / 2,
    )
    s3d.join(leaf, tabs, make_barrels(knuckle_d, pin_d, pitch, axis_x))
    hole_leaf(leaf, hole_d, w, pitch, hole_pitch)
    return leaf


def hole_leaf(leaf, diameter, width, pitch, hole_pitch):
    first = s3d.Frame((width / 2 - diameter, pitch / 4, 0))
    second = s3d.Frame((width / 2 - diameter - pitch / 2, pitch / 4 - hole_pitch / 2, 0))
    s3d.hole(leaf, diameter, on=s3d.grid(1, 2, 0, hole_pitch, on=first))
    s3d.hole(leaf, diameter, on=s3d.grid(1, 2, 0, hole_pitch, on=second))


def make_barrels(large_d, small_d, pitch, axis_x):
    large = s3d.at(
        s3d.extrude("knuckles", s3d.circle(large_d), pitch / 2, both=True),
        rx=90,
        x=axis_x,
        on=s3d.grid(1, 3, 0, pitch),
    )
    small = s3d.at(
        s3d.extrude("pin", s3d.circle(small_d), pitch / 2, both=True),
        rx=90,
        x=axis_x,
        on=s3d.grid(1, 2, 0, pitch),
    )
    return s3d.join(large[0], large[1:], small)
