import sand3d as s3d
import math


def linear_shaft_carriage():
    fixed_guide = fixed_guide_body()
    carriage = sliding_carriage(fixed_guide, "carriage", x=-12.01, y=-28, z=85.8, ry=90)
    upper_guide = guide(carriage, "upper_guide", x=85.78, y=44, z=-7.27, ry=90)
    middle_guide = guide(carriage, "middle_guide", y=56, z=137.21)
    lower_guide = guide(carriage, "lower_guide", x=85.04, y=12, z=-7.27, ry=90)
    return s3d.assembly("linear_shaft_carriage", fixed_guide, carriage, upper_guide, middle_guide, lower_guide)


def fixed_guide_body():
    piece = rod("guide_shaft_3_piece", 4, 250)
    piece = s3d.transform(piece, x=-0.14, y=-28, z=85.8, rz=90)
    return s3d.group("fixed_guide", piece)


def sliding_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(carriage_body(name), on=frame)
    s3d.joint(
        f"{name}_slide",
        carriage,
        s3d.local(parent, -12.01, -28, 85.8, 0, 90, 0),
        kind="prismatic",
        range=(-85.9, 124.1),
    )
    return carriage


def guide(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    piece = s3d.at(guide_body(name), on=frame)
    s3d.joint(f"{name}_slide", piece, s3d.local(parent, x, y, z, rx, ry, rz), kind="prismatic", range=(-25, 25))
    return piece


def carriage_body(name):
    c1 = s3d.transform(shaft_clamp(f"{name}_shaft_clamp_1"), x=-1.5, y=50, z=-7.27, ry=-90)
    c2 = s3d.transform(shaft_clamp(f"{name}_shaft_clamp_2"), x=-1.5, y=6, z=-7.27, ry=90, rz=180)
    cross1 = s3d.transform(rod(f"{name}_cross_shaft_1", 4, 30), x=2, y=28, z=7.73)
    cross2 = s3d.transform(rod(f"{name}_cross_shaft_2", 4, 30), x=2, y=28, z=-22.27)
    return s3d.group(name, c1, c2, cross1, cross2)


def guide_body(name):
    piece = s3d.transform(rod(f"{name}_piece", 4, 250), z=-125, rx=90)
    return s3d.group(name, piece)


def rod(name, d=4, length=250):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def shaft_clamp(
    name,
    w=40,
    d=24,
    h=15,
    flange_d=5,
    flange_h=8,
    stem_w=12,
    head_w=15,
    head_h=9,
    offset=0.23,
    bore_d=8,
    pilot_d=5,
    end_t=1.5,
    mounting_d=4,
    mounting_pitch=30,
    edge_r=1,
):
    base_z = -h / 2
    flange = rounded_block(name, w, flange_d, flange_h, edge_r)
    flange = s3d.at(flange, y=-(d - flange_d) / 2, z=base_z)
    stem = rounded_block("upright", stem_w, d / 2, h, edge_r)
    stem = s3d.at(stem, x=offset, y=-d / 4, z=base_z)
    head = rounded_block("cross_clamp", head_w, d / 2, head_h, edge_r)
    head = s3d.at(head, x=offset, y=d / 4, z=base_z)
    part = s3d.join(flange, stem, head)
    mounting_holes(part, mounting_d, mounting_pitch, d, flange_d, base_z + flange_h / 2)
    s3d.hole(part, bore_d, on=s3d.Frame((0, -d / 4, h / 2)), depth=h - end_t)
    s3d.hole(part, pilot_d, on=s3d.Frame((0, -d / 4, base_z + end_t)), depth=end_t)
    s3d.hole(
        part,
        bore_d,
        on=s3d.Frame((offset + head_w / 2, d / 4, base_z + head_h - end_t * 2), normal=(1, 0, 0)),
        depth=head_w - end_t,
    )
    s3d.hole(
        part,
        pilot_d,
        on=s3d.Frame((offset - head_w / 2 + end_t, d / 4, base_z + head_h - end_t * 2), normal=(1, 0, 0)),
        depth=end_t,
    )
    return part


def rounded_block(name, w, d, h, r):
    block = s3d.box(name, w, d, h)
    return s3d.fillet(block, r)


def mounting_holes(part, diameter, pitch, depth, flange_depth, height):
    frame = s3d.Frame((0, -depth / 2, height), normal=(0, -1, 0))
    return s3d.hole(part, diameter, on=s3d.grid(2, 1, pitch, on=frame), depth=flange_depth)
