import math
import sand3d as s3d


def folding_table():
    part_c = part_c_body()
    part_e_body = table_leg(part_c, "part_e_body", x=-0.02, y=-469.99, z=456.62, rx=90, ry=3, rz=90)
    return s3d.assembly("folding_table", part_c, part_e_body)


def table_leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_e_body = s3d.at(part_e_body_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", part_e_body, frame, kind="continuous")
    return part_e_body


def part_c_body():
    end_panel_1 = s3d.transform(block("end_panel_1_piece", 304.8, 254, 2.29), x=-0.02, y=432.7, z=567.18, rx=-60)
    hinge_bracket_1 = s3d.transform(hinge_bracket("hinge_bracket_1_piece"), x=-133.37, y=-389.99, z=557.08, rx=60)
    hinge_bracket_2 = s3d.transform(hinge_bracket("hinge_bracket_2_piece"), x=133.33, y=415.21, z=557.08, rx=-60)
    end_panel_2 = s3d.transform(block("end_panel_2_piece", 304.8, 254, 2.29), x=-0.02, y=-407.48, z=567.18, rx=60)
    side_rail_1 = s3d.transform(side_rail("side_rail_1_piece"), x=133.33, y=12.61, z=657.54)
    side_rail_2 = s3d.transform(side_rail("side_rail_2_piece"), x=-133.37, y=12.61, z=657.54)
    hinge_bracket_3 = s3d.transform(hinge_bracket("hinge_bracket_3_piece"), x=-133.37, y=415.21, z=557.08, rx=-60)
    hinge_bracket_4 = s3d.transform(hinge_bracket("hinge_bracket_4_piece"), x=133.33, y=-389.99, z=557.08, rx=60)
    tabletop = s3d.transform(block("tabletop_piece", 304.8, 711.2, 2.29), x=-0.02, y=12.61, z=676.85)
    return s3d.group(
        "part_c_body",
        end_panel_1,
        hinge_bracket_1,
        hinge_bracket_2,
        end_panel_2,
        side_rail_1,
        side_rail_2,
        hinge_bracket_3,
        hinge_bracket_4,
        tabletop,
    )


def part_e_body_body(name):
    piece = s3d.transform(part_e(name + "_piece"), x=-1.59, y=-228.6, z=0, ry=90, rz=90)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def hinge_bracket(name, width=38.1, length=254, wall=2.286, radius=3.175, end_angle=30):
    axis = s3d.Frame().turn(rx=90)
    outer = s3d.extrude(name, s3d.rect(width, width, r=radius), length, both=True, on=axis)
    bore = s3d.extrude(
        "core", s3d.rect(width - 2 * wall, width - 2 * wall, r=radius), length + 2 * wall, both=True, on=axis
    )
    s3d.cut(outer, bore)
    return mitred_ends(outer, width, length, end_angle)


def mitred_ends(ob, width, length, angle):
    slope = math.tan(math.radians(angle))
    end = length / 2 - width / 2 * slope
    s3d.split(ob, s3d.Frame((0, -end, 0), normal=(0, 1, slope)), keep="above")
    s3d.split(ob, s3d.Frame((0, end, 0), normal=(0, -1, slope)), keep="above")
    return ob


def side_rail(name, width=38.1, length=711.2, wall=2.286):
    outer = s3d.extrude("outer", s3d.rect(width, width, r=width / 8), length, both=True)
    inner_width = width - 2 * wall
    inner = s3d.extrude("inner", s3d.rect(inner_width, inner_width, r=inner_width / 8), length + 2 * wall, both=True)
    rail = s3d.cut(outer, inner)
    return s3d.at(rail, rx=90)


def part_e(name):
    return block(name, 304.8, 3.18, 457.2)
