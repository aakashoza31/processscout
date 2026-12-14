import math

import sand3d as s3d


def lower_hinge_block_alone():
    b0 = lower_hinge_block_body()
    return s3d.assembly("lower_hinge_block_alone", b0)


def lower_hinge_block_body():
    return s3d.group(
        "lower_hinge_block_body",
        s3d.transform(lower_hinge_block("lower_hinge_block"), x=0, y=0, z=18.94, rx=0, ry=0, rz=0),
    )


def lower_hinge_block(
    name,
    w=35,
    d=40,
    h=35,
    radius=5,
    body_y=18.22,
    axle_y=-19.28,
    slot_w=5,
    slot_l=25,
    slot_floor=1.5,
    bore_d=8.6,
    pin_d=4,
    pin_recess=10.15,
    pin_z=3.17,
    axle_d=4.5,
    index_d=3.7,
    index_r=9.78,
    index_depth=6.5,
):
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=radius), h, both=True), y=body_y)
    s3d.fillet(body, radius, edges="top bottom")
    web = hinge_web(w, h, radius, axle_y, body_y - d / 2 + radius)
    s3d.join(body, web)
    hinge_slot(body, slot_w, slot_l, h, body_y + slot_w / 2, slot_floor)
    longitudinal_bore(body, bore_d, w, body_y + d / 2, -slot_w / 2)
    cross_pin_hole(body, pin_d, -w / 2, body_y + d / 2 - pin_recess, pin_z)
    index_holes(body, axle_d, index_d, index_r, index_depth, axle_y)
    return body


def hinge_web(w, h, radius, axle_y, end_y):
    outline = s3d.poly(
        [
            (-h / 2, end_y),
            (-h / 2, axle_y),
            s3d.arc(center=(0, axle_y), r=h / 2, start=180, end=360),
            (h / 2, end_y),
        ]
    )
    web = s3d.extrude("web", outline, w / 2)
    s3d.fillet(web, radius, edges="top bottom")
    return s3d.at(web, x=-w / 2, ry=90)


def hinge_slot(body, width, length, height, y, floor):
    tool = s3d.at(s3d.box("slot", width, length, height), y=y, z=floor)
    return s3d.cut(body, tool)


def longitudinal_bore(body, diameter, depth, y, z):
    return s3d.hole(body, diameter, on=s3d.Frame((0, y, z), normal=(0, 1, 0)), depth=depth)


def cross_pin_hole(body, diameter, x, y, z):
    return s3d.hole(body, diameter, on=s3d.Frame((x, y, z), normal=(-1, 0, 0)))


def index_holes(body, axle_d, diameter, pitch_radius, depth, y):
    face = s3d.Frame((0, y, 0), normal=(1, 0, 0))
    s3d.hole(body, axle_d, on=face)
    return s3d.hole(body, diameter, on=s3d.ring(8, pitch_radius, on=face), depth=depth)
