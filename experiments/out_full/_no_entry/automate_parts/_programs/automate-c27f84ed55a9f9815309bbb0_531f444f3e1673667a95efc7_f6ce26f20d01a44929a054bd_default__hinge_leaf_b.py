import math

import sand3d as s3d


def hinge_leaf_b_alone():
    b0 = hinge_leaf_b_body()
    return s3d.assembly("hinge_leaf_b_alone", b0)


def hinge_leaf_b_body():
    return s3d.group(
        "hinge_leaf_b_body",
        s3d.transform(hinge_leaf_b("hinge_leaf_b"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def hinge_leaf_b(
    name, width=14, thickness=4, length=50, barrel_d=4, pin_d=2, hole_small=1.83, hole_large=2.67
):
    web_width = width - barrel_d
    wall = thickness / 2
    axis_x = width / 2 - barrel_d / 2
    leaf = s3d.at(
        s3d.extrude(name, s3d.rect(web_width, wall), length, both=True),
        x=-barrel_d / 2,
        y=-wall / 2,
    )
    leaf = add_knuckles(leaf, axis_x, barrel_d, pin_d, length, wall)
    mounting_holes(leaf, hole_small, -wall / 2, length / 10, length, wall)
    mounting_holes(leaf, hole_large, -barrel_d, -length / 10, length, wall)
    return leaf


def add_knuckles(leaf, axis_x, diameter, pin_d, length, wall):
    span = length / 4
    barrel = s3d.at(s3d.extrude("knuckle", s3d.circle(diameter), span, both=True), rx=90)
    s3d.hole(barrel, pin_d, on=s3d.Frame((0, span / 2, 0), normal=(0, 1, 0)))
    bridge = s3d.at(s3d.extrude("root", s3d.rect(diameter / 2, span), wall), x=-diameter / 4)
    s3d.join(barrel, bridge)
    frames = s3d.grid(1, 2, 0, length / 2, on=s3d.Frame((axis_x, 0, length / 8), normal=(0, -1, 0)))
    return s3d.join(leaf, s3d.at(barrel, on=frames))


def mounting_holes(leaf, diameter, x, z, length, wall):
    frames = s3d.grid(1, 2, 0, length * 3 / 5, on=s3d.Frame((x, 0, z), normal=(0, 1, 0)))
    s3d.hole(leaf, diameter, on=frames, depth=wall, csk=(diameter + wall / 2, 90))
