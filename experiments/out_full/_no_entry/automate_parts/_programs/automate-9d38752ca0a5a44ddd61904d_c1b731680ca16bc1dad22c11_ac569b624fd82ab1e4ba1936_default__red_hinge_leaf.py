import math

import sand3d as s3d


def red_hinge_leaf_alone():
    b0 = red_hinge_leaf_body()
    return s3d.assembly("red_hinge_leaf_alone", b0)


def red_hinge_leaf_body():
    return s3d.group(
        "red_hinge_leaf_body",
        s3d.transform(red_hinge_leaf("red_hinge_leaf"), x=0, y=0, z=22.19, rx=0, ry=0, rz=0),
    )


def red_hinge_leaf(
    name,
    width=171.69,
    length=292,
    barrel_d=41,
    bore_d=25,
    thickness=8,
    barrel_x=-63.66,
    plate_right=85.84,
    plate_left=-37.16,
    plate_z=-9,
    knuckle_length=54.4,
    pitch=116.8,
    hole_d=24,
    countersink_d=32,
):
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(plate_right - plate_left, length), thickness, both=True),
        x=(plate_right + plate_left) / 2,
        z=plate_z,
    )
    plate = mounting_holes(plate, hole_d, countersink_d, plate_right, length, plate_z, thickness)
    curl = rolled_knuckle(
        barrel_d, bore_d, barrel_x, plate_left, plate_z, thickness, knuckle_length
    )
    curls = s3d.at(curl, on=s3d.grid(1, 3, 0, pitch))
    return s3d.join(plate, curls)


def mounting_holes(plate, diameter, sink, right, length, z, thickness):
    outer_x = right - 58
    frames = s3d.grid(1, 2, 0, length - 60, on=s3d.Frame((outer_x, 0, z + thickness / 2)))
    s3d.hole(plate, diameter, on=frames, csk=(sink, 53.14))
    s3d.hole(plate, diameter, on=s3d.Frame((right - 30, 0, z + thickness / 2)), csk=(sink, 53.14))
    return plate


def rolled_knuckle(diameter, bore, cx, edge, z, thickness, length):
    outer = diameter / 2
    inner = bore / 2
    a = -15
    b = 285
    profile = s3d.poly(
        [
            (edge, z - thickness / 2),
            (cx + outer * math.cos(math.radians(b)), outer * math.sin(math.radians(b))),
            s3d.arc(center=(cx, 0), r=outer, start=b, end=a),
            (cx + inner * math.cos(math.radians(a)), inner * math.sin(math.radians(a))),
            s3d.arc(center=(cx, 0), r=inner, start=a, end=b),
            (edge, z + thickness / 2),
        ]
    )
    return s3d.at(s3d.extrude("curl", profile, length, both=True), rx=90)
