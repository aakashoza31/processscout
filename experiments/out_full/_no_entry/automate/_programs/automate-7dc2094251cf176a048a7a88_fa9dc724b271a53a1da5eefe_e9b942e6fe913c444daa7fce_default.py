import math
import sand3d as s3d


def sliding_rail_fixture():
    part_a = part_a_body()
    base_carriage = carriage(part_a, "base_carriage", y=-685.8, z=25.4, rx=90)
    part_a_b_body = rail_assembly(base_carriage, "part_a_b_body", z=-1371.6)
    return s3d.assembly("sliding_rail_fixture", part_a, base_carriage, part_a_b_body)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage_body = s3d.at(base_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage_body, frame, kind="prismatic", range=(0, 317.5))
    return carriage_body


def rail_assembly(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rail_body = s3d.at(part_a_b_body(name), on=frame)
    s3d.joint(f"{name}_slide", rail_body, frame, kind="prismatic", range=(0, 685.8))
    return rail_body


def part_a_body():
    guide_rail_1 = s3d.transform(guide_rail("guide_rail_1"), x=-63.5, y=-501.65, z=76.2)
    guide_rail_4 = s3d.transform(guide_rail("guide_rail_4"), x=-12.7, y=-501.65, z=76.2)
    end_spacer_2 = s3d.transform(block("end_spacer_2", 25.4, 25.4, 101.6), x=-38.1, y=-698.5, z=76.2)
    return s3d.group("part_a_body", guide_rail_1, guide_rail_4, end_spacer_2)


def base_carriage_body(name):
    clamp_block_1 = s3d.transform(clamp_block(f"{name}_clamp_block_1"), x=-38.1, y=76.2, z=-342.9, rx=-90)
    base_plate = s3d.transform(block(f"{name}_base_plate", 254, 787.4, 25.4), x=0, y=-12.7, z=-685.8, rx=90)
    clamp_block_2 = s3d.transform(clamp_block(f"{name}_clamp_block_2"), x=-38.1, y=76.2, z=-1028.7, rx=-90)
    return s3d.group(name, clamp_block_1, base_plate, clamp_block_2)


def part_a_b_body(name):
    guide_rail_1 = s3d.transform(guide_rail(f"{name}_guide_rail_1"), x=-63.5, y=50.8, z=184.15, rx=90)
    end_spacer = s3d.transform(block(f"{name}_end_spacer", 25.4, 25.4, 101.6), x=-38.1, y=50.8, z=-12.7, rx=90)
    guide_rail_2 = s3d.transform(guide_rail(f"{name}_guide_rail_2"), x=-12.7, y=50.8, z=184.15, rx=90)
    return s3d.group(name, guide_rail_1, end_spacer, guide_rail_2)


def guide_rail(name, width=25.4, length=419.1, height=101.6):
    rail = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    drill_holes(rail, width)
    return rail


def drill_holes(rail, width):
    diameter = width / 2
    left = s3d.local(rail, x=-width / 2, y=-133.35, ry=90)
    right = s3d.local(rail, x=-width / 2, y=158.75, ry=90)
    s3d.hole(rail, diameter, on=s3d.grid(2, 1, 50.8, on=left))
    s3d.hole(rail, diameter, on=s3d.grid(2, 1, 50.8, on=right))


def clamp_block(name, w=25.4, d=101.6, h=152.4, bore_d=12.7):
    block_ob = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    plane = s3d.Frame((0, 0, -h / 6), normal=(1, 0, 0), up=(0, 0, 1))
    bores = s3d.grid(2, 1, d / 2, on=plane)
    s3d.hole(block_ob, bore_d, on=bores)
    return block_ob


def block(name, sx=25.4, sy=25.4, sz=101.6):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
