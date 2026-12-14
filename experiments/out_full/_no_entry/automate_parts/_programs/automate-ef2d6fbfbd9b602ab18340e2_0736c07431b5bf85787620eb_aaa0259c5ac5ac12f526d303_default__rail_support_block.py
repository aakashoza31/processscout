import math

import sand3d as s3d


def rail_support_block_alone():
    b0 = rail_support_block_body()
    return s3d.assembly("rail_support_block_alone", b0)


def rail_support_block_body():
    return s3d.group(
        "rail_support_block_body",
        s3d.transform(rail_support_block("rail_support_block"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def rail_support_block(
    name,
    w=110,
    d=120,
    h=30,
    rail_d=20.5,
    fixing_d=6.8,
    cross_d=5,
    end_pitch=90,
    fixing_pitch=70,
    side_depth=30,
    cross_depth=20,
):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(block, rail_d, depth=h, on=s3d.grid(1, 2, 0, h))
    s3d.hole(block, fixing_d, on=s3d.grid(2, 2, fixing_pitch, end_pitch).move(z=h / 2))
    side_drills(block, w, end_pitch, fixing_d, side_depth, cross_d, cross_depth)
    s3d.chamfer(block, 0.5, edges="bottom")
    return block


def side_drills(block, width, pitch, diameter, depth, center_d, center_depth):
    for direction in (-1, 1):
        face = s3d.Frame((direction * width / 2, 0, 0), normal=(direction, 0, 0))
        s3d.hole(block, diameter, depth=depth, on=s3d.grid(2, 1, pitch, on=face))
        s3d.hole(block, center_d, depth=center_depth, on=face)
