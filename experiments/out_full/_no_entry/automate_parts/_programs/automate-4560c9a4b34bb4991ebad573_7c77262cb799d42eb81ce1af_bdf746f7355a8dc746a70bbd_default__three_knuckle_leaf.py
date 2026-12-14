import math

import sand3d as s3d


def three_knuckle_leaf_alone():
    b0 = three_knuckle_leaf_body()
    return s3d.assembly("three_knuckle_leaf_alone", b0)


def three_knuckle_leaf_body():
    return s3d.group(
        "three_knuckle_leaf_body",
        s3d.transform(three_knuckle_leaf("three_knuckle_leaf"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def three_knuckle_leaf(
    name,
    w=55,
    length=100,
    shaft_d=10,
    bore_d=7,
    plate_t=3,
    plate_top=-0.5,
    gap_edge=16.93,
    pitch=40,
):
    axis_x = (w - shaft_d) / 2
    plate_w = gap_edge + w / 2
    leaf = s3d.at(
        s3d.extrude(name, s3d.rect(plate_w, length), plate_t, both=True),
        x=(gap_edge - w / 2) / 2,
        z=plate_top - plate_t / 2,
    )
    frames = s3d.grid(1, 3, 0, pitch)
    return add_knuckles(
        leaf, frames, axis_x, gap_edge, pitch / 2, shaft_d, bore_d, plate_t, plate_top
    )


def add_knuckles(leaf, frames, axis_x, gap_edge, knuckle_l, shaft_d, bore_d, plate_t, plate_top):
    tang = s3d.at(
        s3d.extrude("tang", s3d.rect(axis_x - gap_edge, knuckle_l), plate_t, both=True),
        x=(axis_x + gap_edge) / 2,
        z=plate_top - plate_t / 2,
    )
    barrel = s3d.at(
        s3d.extrude("barrel", s3d.circle(shaft_d), knuckle_l, both=True), x=axis_x, rx=90
    )
    knuckle = s3d.join(barrel, tang)
    s3d.hole(knuckle, bore_d, on=s3d.Frame((axis_x, knuckle_l / 2, 0), (0, 1, 0)))
    return s3d.join(leaf, s3d.at(knuckle, on=frames))
