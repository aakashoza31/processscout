import sand3d as s3d
import math


def part_b_assembly():
    left_leg = left_leg_body()
    part_c_body = crosshead(left_leg, "part_c_body", x=110.03, y=-0.03, z=0.01)
    right_leg = leg(part_c_body, "right_leg", x=-220, z=500, rx=-180)
    return s3d.assembly("part_b_assembly", left_leg, part_c_body, right_leg)


def crosshead(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crosshead_body = part_c_body(f"{name}")
    crosshead_body = s3d.at(crosshead_body, on=frame)
    s3d.joint(f"{name}_slide", crosshead_body, frame, kind="prismatic", range=(-290, 0))
    return crosshead_body


def leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    leg_body = right_leg_body(f"{name}")
    leg_body = s3d.at(leg_body, on=frame)
    s3d.joint(f"{name}_slide", leg_body, frame, kind="prismatic", range=(-460, 0))
    return leg_body


def left_leg_body():
    piece = outer_tube("outer_tube_1")
    piece = s3d.transform(piece, x=110.03, y=-0.03, z=250.01, rx=0, ry=0, rz=0)
    return s3d.group("left_leg", piece)


def part_c_body(name):
    inner_tube_1 = inner_tube(f"{name}_inner_tube_1")
    inner_tube_1 = s3d.transform(inner_tube_1, x=0, y=0, z=590, rx=0, ry=0, rz=0)
    inner_tube_2 = inner_tube(f"{name}_inner_tube_2")
    inner_tube_2 = s3d.transform(inner_tube_2, x=-220, y=0, z=590, rx=0, ry=0, rz=0)
    part_c_piece = part_c(f"{name}_part_c")
    part_c_piece = s3d.transform(part_c_piece, x=-110, y=0, z=900, rx=90, ry=0, rz=0)
    return s3d.group(name, inner_tube_1, inner_tube_2, part_c_piece)


def right_leg_body(name):
    piece = outer_tube(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=250, rx=180, ry=0, rz=0)
    return s3d.group(name, piece)


def inner_tube(name, width=60, length=600, wall=1, gap=3):
    inner_outer = width - 2 * (wall + gap)
    inner_wall = wall
    outer = s3d.extrude("outer", s3d.rect(width, width), length, both=True)
    outer_void = s3d.extrude("outer_void", s3d.rect(width - 2 * wall, width - 2 * wall), length + 2, both=True)
    inner = s3d.extrude("inner", s3d.rect(inner_outer, inner_outer), length, both=True)
    inner_void = s3d.extrude(
        "inner_void", s3d.rect(inner_outer - 2 * inner_wall, inner_outer - 2 * inner_wall), length + 2, both=True
    )
    outer_wall = s3d.cut(outer, outer_void)
    inner_wall_shape = s3d.cut(inner, inner_void)
    bridge_outer = s3d.extrude("bridge_outer", s3d.rect(width - 2 * wall, width - 2 * wall), wall, both=True)
    bridge_hole = s3d.extrude("bridge_hole", s3d.rect(inner_outer, inner_outer), wall + 2, both=True)
    bridge = s3d.at(s3d.cut(bridge_outer, bridge_hole), z=length / 2 - wall / 2)
    return s3d.join(outer_wall, inner_wall_shape, bridge)


def outer_tube(name, width=70, length=500, wall=1, gap=3):
    outer_skin = square_tube("outer_skin", width, length, wall)
    inner_width = width - 2 * wall - 2 * gap
    inner_skin = s3d.at(square_tube("inner_skin", inner_width, length, wall))
    return s3d.join(outer_skin, inner_skin)


def square_tube(name, width, length, wall):
    outside = s3d.extrude(name, s3d.rect(width, width), length, both=True)
    inside = s3d.extrude("bore", s3d.rect(width - 2 * wall, width - 2 * wall), length, both=True)
    return s3d.cut(outside, inside)


def part_c(name, w=290, d=120, h=70, radius=70, wall=2.5, leg_wall=5):
    spacing = w / 2 - radius
    cy = d / 2 - radius
    outline = u_outline(spacing, radius, cy, -d / 2, spacing, cy)
    part = s3d.extrude(name, outline, h, both=True)
    cavity = u_outline(spacing, radius - wall, cy, -d / 2, spacing + leg_wall, cy + wall, w / 2 - leg_wall)
    tool = s3d.extrude("cavity", cavity, h - 2 * wall, both=True)
    part = s3d.cut(part, tool)
    return leg_details(part, spacing, radius, d, h, wall, leg_wall, cy)


def u_outline(spacing, radius, cy, bottom, notch_x, notch_y, side=None):
    if side is None:
        side = spacing + radius
    return s3d.poly(
        [
            (-side, bottom),
            (-side, cy),
            (-spacing - radius, cy),
            s3d.arc(center=(-spacing, cy), r=radius, start=180, end=90),
            (spacing, cy + radius),
            s3d.arc(center=(spacing, cy), r=radius, start=90, end=0),
            (side, cy),
            (side, bottom),
            (notch_x, bottom),
            (notch_x, notch_y),
            (-notch_x, notch_y),
            (-notch_x, bottom),
        ]
    )


def leg_details(part, spacing, radius, depth, height, wall, leg_wall, cy):
    width = radius - 2 * leg_wall
    length = depth / 2 + cy
    skin = s3d.extrude("leg_skin", s3d.rect(width, length), leg_wall - wall, both=True)
    skin = s3d.at(skin, x=spacing + radius / 2, y=-depth / 2 + length / 2, z=height / 2 - (leg_wall + wall) / 2)
    bottom = s3d.transform(s3d.copy(skin), mirror="z")
    pair = s3d.join(skin, bottom)
    other = s3d.transform(s3d.copy(pair), mirror="x")
    partition = s3d.extrude("partition", s3d.rect(width, wall), height - 2 * wall, both=True)
    partition = s3d.at(partition, x=spacing + radius / 2, y=cy + wall / 2)
    return s3d.join(part, pair, other, partition)
