import math

import sand3d as s3d


def hinge_leaf_b_alone():
    b0 = hinge_leaf_b_body()
    return s3d.assembly("hinge_leaf_b_alone", b0)


def hinge_leaf_b_body():
    return s3d.group(
        "hinge_leaf_b_body",
        s3d.transform(hinge_leaf_b("hinge_leaf_b"), x=0, y=0, z=5.16, rx=0, ry=0, rz=0),
    )


def hinge_leaf_b(
    name,
    w=23.5,
    d=30,
    bottom=-4.78,
    axis_x=-7.59,
    axis_z=0.72,
    barrel_d=8,
    barrel_l=7.6,
    pitch=14.95,
    hole_d=4.5,
    screw_pitch=14,
):
    left = axis_x + barrel_d / 2
    edge = 11.2
    end = 6.2
    cy = -0.25
    outline = s3d.poly(
        [
            (left, cy - d / 2),
            (end, cy - d / 2),
            s3d.tangent_arc((edge, cy - 10)),
            s3d.arc(center=(-63.09, cy), r=75, start=-7.662, end=7.662),
            s3d.tangent_arc((end, cy + d / 2)),
            (left, cy + d / 2),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, -bottom + 1), z=bottom)
    crown = s3d.at(s3d.sphere("crown", 178), x=-1.89, y=cy, z=-88.78 - 178 / 2)
    plate = s3d.intersect(plate, crown)
    plate = s3d.fillet(plate, 0.5, edges="all")
    plate = screw_holes(plate, hole_d, screw_pitch, cy)
    knuckle = hinge_knuckle(axis_x, axis_z, barrel_d, barrel_l, bottom)
    knuckles = s3d.at(knuckle, on=s3d.grid(1, 2, 0, pitch), y=cy + (d - barrel_l - pitch) / 2)
    return s3d.join(plate, knuckles)


def screw_holes(ob, d, pitch, cy):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((3.91, cy, 0.1)))
    s3d.hole(ob, d * 2, on=frames, depth=0.68)
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((3.91, cy, -0.58)))
    return s3d.hole(ob, d, on=frames, csk=(d * 2, 90))


def hinge_knuckle(x, z, d, length, bottom):
    profile = s3d.poly(
        [
            (x + d / 2, z),
            s3d.arc(center=(x, z), r=d / 2, start=0, end=240),
            (x + d / 2 - d * 0.3, bottom),
            (x + d / 2, bottom),
        ]
    )
    ob = s3d.extrude("knuckle", profile, length, both=True)
    s3d.hole(ob, 3, on=(x, z))
    return s3d.at(ob, rx=90)
