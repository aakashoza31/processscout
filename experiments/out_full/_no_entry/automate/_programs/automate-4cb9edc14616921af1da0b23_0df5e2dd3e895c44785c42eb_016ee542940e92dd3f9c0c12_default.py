import math
import sand3d as s3d


def bench_vise():
    part_f = part_f_body()
    moving_carriage = carriage(part_f, "moving_carriage", x=-112.19, y=-29.98, z=24.95, ry=-90)
    return s3d.assembly("bench_vise", part_f, moving_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_carriage = s3d.at(moving_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_carriage, frame, kind="prismatic", range=(0, 41))
    return moving_carriage


def part_f_body():
    fixed_jaw = s3d.transform(block("a_fixed_jaw", 20, 60, 25), x=-22.19, y=0.02, z=12.45)
    vise_base_piece = s3d.transform(vise_base("a_vise_base"), x=-82.19, y=0.02, z=24.95)
    return s3d.group("part_f_body", fixed_jaw, vise_base_piece)


def moving_carriage_body(name):
    top_pin_piece = s3d.transform(top_pin(f"{name}_top_pin"), x=123.5, y=30, z=-47.31, ry=90)
    operating_handle_piece = s3d.transform(operating_handle(f"{name}_operating_handle"), x=25.5, y=30, z=-168.36, ry=90)
    moving_jaw_piece = s3d.transform(block(f"{name}_moving_jaw", 40, 60, 25), x=63.5, y=30, z=-47.31, ry=90)
    adjustment_knob_piece = s3d.transform(adjustment_knob(f"{name}_adjustment_knob"), x=93.5, y=30, z=-47.31, ry=90)
    slider_block_piece = s3d.transform(slider_block(f"{name}_slider_block"), x=25.5, y=30, z=-59.81, ry=90)
    return s3d.group(
        name, top_pin_piece, operating_handle_piece, moving_jaw_piece, adjustment_knob_piece, slider_block_piece
    )


def top_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(28.66), 25.0, both=True))


def operating_handle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.0), 152.1, both=True), ry=90)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def adjustment_knob(name, w=52.57, d=50, h=35):
    return s3d.extrude(name, s3d.polygon(10, w), h, both=True)


def vise_base(name, w=100, d=60, h=50):
    base = s3d.extrude(name, s3d.rect(w, d), h / 2, both=True)
    s3d.at(base, z=-h / 4)
    jaw = s3d.at(s3d.extrude("jaw", s3d.rect(w / 5, d), h, both=True), x=-2 * w / 5)
    s3d.join(base, jaw)
    return base


def slider_block(name, w=65, d=60, h=51, shaft_d=25, shaft_l=25, bore_d=22):
    block_w = w - shaft_l
    block_x = -shaft_l / 2
    block_ob = s3d.at(s3d.extrude(name, s3d.rect(block_w, d), h, both=True), x=block_x)
    block_ob = through_bore(block_ob, bore_d, block_x)
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.at(shaft, x=(w - shaft_l) / 2, ry=90)
    return s3d.join(block_ob, shaft)


def through_bore(block_ob, diameter, x):
    return s3d.hole(block_ob, diameter, on=(x, 0))
