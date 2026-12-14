import math
import sand3d as s3d


def slotted_plate_fixture():
    plate_base = plate_base_body()
    bolt_carriage = bolt(plate_base, "bolt_carriage", x=-11.05, y=-14.57, z=25.02)
    return s3d.assembly("slotted_plate_fixture", plate_base, bolt_carriage)


def bolt(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bolt_carriage = s3d.at(bolt_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", bolt_carriage, frame, kind="prismatic", range=(-2.5, 2.5))
    return bolt_carriage


def plate_base_body():
    hex_nut_piece = s3d.transform(hex_nut("plate_base_hex_nut"), x=-11.05, y=-14.57, z=2.52)
    slotted_mounting_plate_piece = s3d.transform(
        slotted_mounting_plate("plate_base_slotted_mounting_plate"), x=0.02, y=0.03, z=10.02, rx=-90
    )
    return s3d.group("plate_base", hex_nut_piece, slotted_mounting_plate_piece)


def bolt_carriage_body(name):
    bolt_carriage_piece = s3d.transform(hex_head_bolt(f"{name}_piece"), z=-12.5)
    return s3d.group(name, bolt_carriage_piece)


def hex_head_bolt(name, width=13.25, across_flats=11.48, shaft_d=8, shaft_l=20, head_h=5):
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.at(shaft, z=-2.5)
    head = s3d.extrude("head", s3d.polygon(6, width), head_h, both=True)
    head = s3d.at(head, z=10)
    s3d.join(shaft, head)
    return shaft


def hex_nut(name, across=12.17, height=5, bore=8):
    blank = s3d.extrude(name, s3d.polygon(6, across / 0.9659), height)
    blank = s3d.at(blank, z=-height / 2, rz=15)
    s3d.hole(blank, bore)
    return blank


def slotted_mounting_plate(
    name,
    width=249.8,
    thickness=10,
    height=115,
    rib_width=14,
    rib_pitch=90.06,
    rib_center=-11.07,
    rib_top=49.4,
    rib_bottom=-11.3,
    bridge_height=13.9,
    hole_d=8,
    hole_z=-14.6,
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, thickness / 2), height, both=True), y=thickness / 4)
    plate = mounting_bore(plate, hole_d, rib_center, hole_z)
    bracket = rear_frame(rib_width, rib_pitch, rib_center, rib_top, rib_bottom, bridge_height, thickness / 2)
    return s3d.join(plate, bracket)


def mounting_bore(plate, diameter, x, z):
    return s3d.hole(plate, diameter, on=s3d.Frame((x, 0, z), normal=(0, -1, 0)))


def rear_frame(w, pitch, center, top, bottom, bridge, depth):
    rib = s3d.extrude("rib", s3d.rect(w, depth), top - bottom, both=True)
    ribs = s3d.at(rib, on=s3d.grid(2, 1, pitch).move(x=center, y=-depth / 2, z=(top + bottom) / 2))
    bar = s3d.at(s3d.box("bridge", pitch + w, depth, bridge), x=center, y=-depth / 2, z=top - bridge)
    return s3d.join(bar, ribs)
