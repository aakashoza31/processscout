import math

import sand3d as s3d


def upper_hinge_block_alone():
    b0 = upper_hinge_block_body()
    return s3d.assembly("upper_hinge_block_alone", b0)


def upper_hinge_block_body():
    return s3d.group(
        "upper_hinge_block_body",
        s3d.transform(upper_hinge_block("upper_hinge_block"), x=0, y=0, z=18.94, rx=0, ry=0, rz=0),
    )


def upper_hinge_block(
    name,
    w=35,
    base_depth=25,
    lug_length=17.5,
    lug_y=11.78,
    rear_y=-30.72,
    edge_r=5,
    bore_d=14,
    pilot_d=4.1,
    mount_d=8.2,
    pattern_d=3.5,
    pattern_r=9.77,
    web=7.5,
    small_depth=6.5,
):
    block = s3d.at(
        s3d.extrude(name, s3d.rect(w, base_depth), w, both=True), y=rear_y + base_depth / 2
    )
    block = s3d.fillet(block, edge_r)
    lug = hinge_lug("lug", w, lug_length, lug_y, rear_y + edge_r, edge_r)
    block = s3d.join(block, lug)
    block = mounting_bore(block, mount_d, rear_y, base_depth - bore_d / 2)
    block = lug_bores(
        block, bore_d, pilot_d, pattern_d, pattern_r, lug_y, lug_length, web, small_depth
    )
    return block


def hinge_lug(name, diameter, length, center_y, start_y, radius_edge):
    radius = diameter / 2
    outline = s3d.poly(
        [
            (start_y, -radius),
            (center_y, -radius),
            s3d.arc(center=(center_y, 0), r=radius, start=-90, end=90),
            (start_y, radius),
        ]
    )
    lug = s3d.extrude(name, outline, length)
    lug = s3d.fillet(lug, radius_edge, edges="top bottom")
    return s3d.at(lug, rx=90, rz=90)


def mounting_bore(ob, diameter, rear, depth):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.Frame((0, rear, 0), normal=(0, -1, 0)))


def lug_bores(ob, diameter, pilot, small, pitch_radius, center_y, length, web, small_depth):
    ob = s3d.hole(
        ob, diameter, depth=length - web, on=s3d.Frame((length, center_y, 0), normal=(1, 0, 0))
    )
    face = s3d.Frame((0, center_y, 0), normal=(-1, 0, 0))
    ob = s3d.hole(ob, pilot, depth=web, on=face)
    return s3d.hole(ob, small, depth=small_depth, on=s3d.ring(8, pitch_radius, on=face))
