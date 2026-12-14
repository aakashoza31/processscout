import math

import sand3d as s3d


def sliding_jaw_alone():
    b0 = sliding_jaw_body()
    return s3d.assembly("sliding_jaw_alone", b0)


def sliding_jaw_body():
    return s3d.group(
        "sliding_jaw_body",
        s3d.transform(sliding_jaw("sliding_jaw"), x=0, y=0, z=13.12, rx=0, ry=0, rz=0),
    )


def sliding_jaw(
    name,
    width=76.2,
    height=25.4,
    thickness=6.35,
    outer_d=35.28,
    inner_d=22.58,
    arc_y=-11.13,
    back_y=-7.96,
    corner=5.08,
    edge_r=1.02,
    hole_d=5.59,
    hole_x=33.02,
    hole_z=7.62,
):
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(width, height, r=corner), thickness, both=True),
        rx=90,
        y=back_y + thickness / 2,
    )
    bow = s3d.at(s3d.extrude("bow", s3d.circle(outer_d), height, both=True), y=arc_y)
    trim = s3d.at(
        s3d.extrude("trim", s3d.rect(width, outer_d), height, both=True), y=back_y + outer_d / 2
    )
    bow = s3d.intersect(bow, trim)
    plate = s3d.join(plate, bow)
    plate = central_opening(plate, inner_d, arc_y)
    plate = mounting_holes(plate, hole_d, hole_x, hole_z)
    return plate


def central_opening(ob, diameter, y):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, y, 0)))


def mounting_holes(ob, diameter, x, z):
    return s3d.hole(ob, diameter, on=s3d.grid(2, 2, 2 * x, 2 * z, on=s3d.bbox(ob, "-Y")))
