import math

import sand3d as s3d


def part_c_alone():
    b0 = part_c_body()
    return s3d.assembly("part_c_alone", b0)


def part_c_body():
    return s3d.group(
        "part_c_body",
        s3d.transform(part_c("part_c"), x=0, y=0, z=35, rx=0, ry=0, rz=0),
    )


def part_c(name, w=290, d=120, h=70, radius=70, wall=2.5, leg_wall=5):
    spacing = w / 2 - radius
    cy = d / 2 - radius
    outline = u_outline(spacing, radius, cy, -d / 2, spacing, cy)
    part = s3d.extrude(name, outline, h, both=True)
    cavity = u_outline(
        spacing, radius - wall, cy, -d / 2, spacing + leg_wall, cy + wall, w / 2 - leg_wall
    )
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
    skin = s3d.at(
        skin,
        x=spacing + radius / 2,
        y=-depth / 2 + length / 2,
        z=height / 2 - (leg_wall + wall) / 2,
    )
    bottom = s3d.transform(s3d.copy(skin), mirror="z")
    pair = s3d.join(skin, bottom)
    other = s3d.transform(s3d.copy(pair), mirror="x")
    partition = s3d.extrude("partition", s3d.rect(width, wall), height - 2 * wall, both=True)
    partition = s3d.at(partition, x=spacing + radius / 2, y=cy + wall / 2)
    return s3d.join(part, pair, other, partition)
