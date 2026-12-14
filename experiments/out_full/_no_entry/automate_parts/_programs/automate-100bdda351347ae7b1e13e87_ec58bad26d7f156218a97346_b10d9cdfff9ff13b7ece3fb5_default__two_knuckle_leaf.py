import math

import sand3d as s3d


def two_knuckle_leaf_alone():
    b0 = two_knuckle_leaf_body()
    return s3d.assembly("two_knuckle_leaf_alone", b0)


def two_knuckle_leaf_body():
    return s3d.group(
        "two_knuckle_leaf_body",
        s3d.transform(two_knuckle_leaf("two_knuckle_leaf"), x=0, y=0, z=2.4, rx=0, ry=0, rz=0),
    )


def two_knuckle_leaf(
    name,
    width=17.49,
    length=50.8,
    thickness=1.02,
    barrel_d=4.81,
    bore_d=2.78,
    knuckle_length=12.07,
    knuckle_pitch=21.06,
    edge_x=3.94,
    axis_x=6.34,
    hole_d=4.19,
    sink_d=5.38,
    hole_pitch=18.26,
):
    radius = barrel_d / 2
    left = -width / 2
    sheet_z = radius - thickness / 2
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(edge_x - left, length), thickness, both=True),
        x=(edge_x + left) / 2,
        z=sheet_z,
    )
    tabs = s3d.at(
        s3d.extrude("tabs", s3d.rect(axis_x - edge_x, knuckle_length), thickness, both=True),
        on=s3d.grid(1, 2, 0, knuckle_pitch),
        x=(axis_x + edge_x) / 2,
        z=sheet_z,
    )
    plate = s3d.join(plate, tabs)
    plate = mounting_holes(
        plate, hole_d, sink_d, hole_pitch, (left + axis_x) / 2, radius - thickness
    )
    roll = rolled_knuckle(barrel_d, bore_d, knuckle_length)
    rolls = s3d.at(roll, on=s3d.grid(1, 2, 0, knuckle_pitch), x=axis_x)
    return s3d.join(plate, rolls)


def mounting_holes(ob, diameter, sink_d, pitch, x, bottom):
    frames = s3d.grid(1, 3, 0, pitch, on=s3d.Frame((x, 0, bottom), normal=(0, 0, -1)))
    return s3d.hole(ob, diameter, on=frames, csk=(sink_d, 82))


def rolled_knuckle(diameter, bore, length):
    profile = s3d.poly(
        [s3d.arc(r=diameter / 2, start=140, end=450), s3d.arc(r=bore / 2, start=450, end=140)]
    )
    return s3d.at(s3d.extrude("roll", profile, length, both=True), rx=90)
