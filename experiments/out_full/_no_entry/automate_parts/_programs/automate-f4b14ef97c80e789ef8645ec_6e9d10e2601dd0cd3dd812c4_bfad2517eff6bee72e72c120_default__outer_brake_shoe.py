import math

import sand3d as s3d


def outer_brake_shoe_alone():
    b0 = outer_brake_shoe_body()
    return s3d.assembly("outer_brake_shoe_alone", b0)


def outer_brake_shoe_body():
    return s3d.group(
        "outer_brake_shoe_body",
        s3d.transform(outer_brake_shoe("outer_brake_shoe"), x=0, y=0, z=80.59, rx=0, ry=0, rz=0),
    )


def outer_brake_shoe(
    name,
    w=55.83,
    d=32,
    h=161.19,
    inner_d=180,
    wall=1.5,
    centre_x=-69.71,
    centre_z=-0.46,
    end_angle=62,
    rib_d=40,
    rib_wall=1,
    rib_depth=4,
    hole_d=7.5,
    hole_x=-17.71,
    hole_pitch=148.4,
):
    path = s3d.arc(
        center=(centre_x, centre_z), r=inner_d / 2 + wall / 2, start=-end_angle, end=end_angle
    )
    shoe = s3d.extrude(name, s3d.stroke(path, wall), d, both=True)
    shoe = s3d.at(shoe, rx=90)
    limit = s3d.at(
        s3d.extrude("rib_limit", s3d.circle(inner_d + wall * 2), d, both=True),
        rx=90,
        x=centre_x,
        z=centre_z,
    )
    ribs = edge_ribs(rib_d, rib_wall, rib_depth, d, centre_z)
    ribs = s3d.intersect(ribs, limit)
    shoe = s3d.join(shoe, ribs)
    shoe = mounting_holes(shoe, hole_d, hole_x, hole_pitch)
    return shoe


def edge_ribs(diameter, wall, depth, width, z_centre):
    rib = s3d.extrude("rib", s3d.circle(diameter), depth, both=True)
    rib = s3d.hole(rib, diameter - 2 * wall)
    rib = s3d.at(rib, rx=90, x=36.79, y=width / 2 - depth / 2, z=7.71)
    back = s3d.transform(s3d.copy(rib), mirror="y")
    lower = s3d.at(s3d.copy(rib), x=30, z=-28)
    lower_back = s3d.transform(s3d.copy(lower), mirror="y")
    end = s3d.at(s3d.copy(rib), x=-4.29, z=-86.27)
    end_back = s3d.transform(s3d.copy(end), mirror="y")
    top = s3d.transform(s3d.copy(end), mirror="z", z=2 * z_centre)
    top_back = s3d.transform(s3d.copy(top), mirror="y")
    return s3d.join(rib, back, lower, lower_back, end, end_back, top, top_back)


def mounting_holes(shoe, diameter, x, pitch):
    return s3d.hole(shoe, diameter, on=s3d.Frame((x, 0, 0)))
