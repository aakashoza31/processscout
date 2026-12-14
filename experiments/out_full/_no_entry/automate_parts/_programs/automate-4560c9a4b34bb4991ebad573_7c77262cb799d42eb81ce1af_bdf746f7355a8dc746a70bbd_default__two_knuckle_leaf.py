import math

import sand3d as s3d


def two_knuckle_leaf_alone():
    b0 = two_knuckle_leaf_body()
    return s3d.assembly("two_knuckle_leaf_alone", b0)


def two_knuckle_leaf_body():
    return s3d.group(
        "two_knuckle_leaf_body",
        s3d.transform(two_knuckle_leaf("two_knuckle_leaf"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def two_knuckle_leaf(
    name,
    width=55,
    length=100,
    thickness=3,
    barrel_d=10,
    bore_d=7,
    barrel_length=20,
    pitch=40,
    edge_x=15.53,
):
    axis_x = (width - barrel_d) / 2
    plate_width = width / 2 + edge_x
    plate_z = -(bore_d - thickness) / 2
    leaf = s3d.at(
        s3d.extrude(name, s3d.rect(plate_width, length), thickness, both=True),
        x=(edge_x - width / 2) / 2,
        z=plate_z,
    )
    return add_knuckles(
        leaf, axis_x, edge_x, plate_z, thickness, barrel_d, bore_d, barrel_length, pitch
    )


def add_knuckles(leaf, axis_x, edge_x, plate_z, thickness, barrel_d, bore_d, barrel_length, pitch):
    frames = s3d.grid(1, 2, 0, pitch)
    tabs = s3d.at(
        s3d.extrude("tabs", s3d.rect(axis_x - edge_x, barrel_length), thickness, both=True),
        on=frames,
        x=(axis_x + edge_x) / 2,
        z=plate_z,
    )
    barrels = s3d.at(
        s3d.extrude("knuckles", s3d.circle(barrel_d), barrel_length, both=True),
        on=frames,
        x=axis_x,
        rx=90,
    )
    leaf = s3d.join(leaf, tabs, barrels)
    return s3d.hole(leaf, bore_d, on=s3d.Frame((axis_x, 0, 0), normal=(0, 1, 0)))
