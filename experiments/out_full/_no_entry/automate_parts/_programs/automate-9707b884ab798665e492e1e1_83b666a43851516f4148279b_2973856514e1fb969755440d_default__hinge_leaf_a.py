import math

import sand3d as s3d


def hinge_leaf_a_alone():
    b0 = hinge_leaf_a_body()
    return s3d.assembly("hinge_leaf_a_alone", b0)


def hinge_leaf_a_body():
    return s3d.group(
        "hinge_leaf_a_body",
        s3d.transform(hinge_leaf_a("hinge_leaf_a"), x=0, y=0, z=5.16, rx=0, ry=0, rz=0),
    )


def hinge_leaf_a(
    name,
    w=24.05,
    d=30.72,
    t=10.31,
    hole_d=4.5,
    knuckle_d=8,
    axis_x=7.59,
    axis_z=0.72,
    bottom=-4.78,
    leaf_edge=3.59,
    pitch=15,
    knuckle_l=7.39,
    corner=5,
    crown_d=178,
    outer_r=75,
):
    y_mid = 0.25
    leaf_left = axis_x + knuckle_d / 2 - w + 0.55
    depth = 2 * pitch
    height = -bottom + 0.22
    right_bottom = leaf_edge + height / 4
    curve_x = leaf_left + outer_r
    corner_y = depth / 2 - corner
    corner_x = curve_x - math.sqrt((outer_r - corner) ** 2 - corner_y**2)
    angle = math.degrees(math.atan2(corner_y, curve_x - corner_x))
    profile = s3d.poly(
        [
            (right_bottom, -depth / 2),
            (corner_x, -depth / 2),
            s3d.arc(center=(corner_x, -corner_y), r=corner, start=270, end=180 + angle),
            s3d.arc(center=(curve_x, 0), r=outer_r, start=180 + angle, end=180 - angle),
            s3d.arc(center=(corner_x, corner_y), r=corner, start=180 - angle, end=90),
            (right_bottom, depth / 2),
        ]
    )
    plate = s3d.at(s3d.extrude(name, profile, height), y=y_mid, z=bottom)
    plate = s3d.fillet(plate, 2, edges="top")
    crown = s3d.at(s3d.sphere("crown", crown_d), x=1.89, y=y_mid, z=-crown_d + 0.22)
    plate = s3d.intersect(plate, crown)
    edge_profile = s3d.poly(
        [
            (leaf_left, bottom),
            (right_bottom, bottom),
            (leaf_edge, height + bottom),
            (leaf_left, height + bottom),
        ]
    )
    edge_tool = s3d.at(s3d.extrude("edge slope", edge_profile, depth, both=True), rx=90, y=y_mid)
    plate = s3d.intersect(plate, edge_tool)
    plate = s3d.soften(plate, 0.5)
    plate = fasteners(plate, hole_d, axis_x - 11.5, y_mid, pitch - 1, height + bottom)
    knuckle = hinge_knuckle(knuckle_d, knuckle_l, axis_x, axis_z, bottom, leaf_edge)
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, y_mid - pitch / 4, 0)))
    return s3d.join(plate, s3d.at(knuckle, on=frames))


def fasteners(ob, d, x, y, pitch, top):
    return s3d.hole(ob, d, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, y, top))), csk=(d * 2, 90))


def hinge_knuckle(d, length, x, z, bottom, edge):
    barrel = s3d.extrude("knuckle", s3d.circle(d), length, both=True)
    barrel = s3d.fillet(barrel, 0.3, edges="top bottom")
    barrel = s3d.hole(barrel, 3)
    barrel = s3d.at(barrel, rx=90, x=x, z=z)
    web = s3d.extrude(
        "web",
        s3d.poly([(edge, bottom), (x - d / 4, bottom), (x + d / 4, z - d / 2), (edge, z)]),
        length,
        both=True,
    )
    return s3d.join(barrel, s3d.at(web, rx=90))
