import sand3d as s3d


def part_b_assembly():
    part_b = part_b_body()
    sliding_carriage = carriage(
        part_b, "sliding_carriage", x=-259.39, y=-302.98, z=329.14, rx=-89.93, ry=4.79, rz=-89.15
    )
    return s3d.assembly("part_b_assembly", part_b, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(0, 824.3))
    return sliding_carriage


def part_b_body():
    guide_rail_piece = s3d.transform(
        guide_rail("part_b_guide_rail"), x=184.04, y=-296.48, z=329.69, rx=0.07, ry=4.79, rz=-89.15
    )
    frame_member_1 = s3d.transform(
        block("part_b_frame_member_1", 25.4, 609.6, 25.4), x=547.81, y=-26.56, z=670.94, rx=89.16, ry=85.21, rz=90
    )
    frame_member_2 = s3d.transform(
        block("part_b_frame_member_2", 25.4, 609.6, 25.4), x=547.81, y=26.51, z=38.16, rx=89.16, ry=85.21, rz=90
    )
    frame_member_3 = s3d.transform(
        block("part_b_frame_member_3", 25.4, 609.6, 25.4), x=552.11, y=-291.07, z=330.14, rx=-85.21, ry=-0.07, rz=0.84
    )
    return s3d.group("part_b_body", guide_rail_piece, frame_member_1, frame_member_2, frame_member_3)


def sliding_carriage_body(name):
    slotted_bracket_piece = s3d.transform(
        slotted_bracket(f"{name}_slotted_bracket"), x=-87.38, y=0, z=-228.21, rx=0, ry=-90, rz=-90
    )
    sliding_rod_piece = s3d.transform(sliding_rod(f"{name}_sliding_rod"), x=0, y=0, z=-152.4, rx=-90, ry=0, rz=0)
    spacer_block_piece = s3d.transform(
        block(f"{name}_spacer_block", 25.4, 76.2, 25.4), x=-50.8, y=0, z=-291.71, rx=0, ry=0, rz=90
    )
    return s3d.group(name, slotted_bracket_piece, sliding_rod_piece, spacer_block_piece)


def slotted_bracket(name, w=101.6, t=3.05, h=25.4):
    plate = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    plate = s3d.transform(plate, rx=90)
    tool = s3d.extrude("slot_tool", s3d.slot(86.3, 11.61), t + 2, both=True)
    tool = s3d.transform(tool, x=0.15, z=-0.4, rx=90)
    s3d.cut(plate, tool)
    return plate


def guide_rail(name, width=25.4, length=761.63, wall=3.17):
    outside = s3d.extrude(name, s3d.rect(width, width), length, both=True)
    inside = s3d.extrude("core", s3d.rect(width - 2 * wall, width - 2 * wall), length + 2, both=True)
    outside = s3d.at(outside, rx=90)
    inside = s3d.at(inside, rx=90)
    return s3d.cut(outside, inside)


def sliding_rod(name, w=25.4, length=304.8):
    neck = w * 0.75
    head_len = w
    shaft_len = length - head_len
    shaft = s3d.at(s3d.extrude("shaft", s3d.rect(neck, neck), shaft_len, both=True), rx=90, y=-head_len / 2)
    head = s3d.at(s3d.extrude("head", s3d.rect(w, w), head_len, both=True), rx=90, y=length / 2 - head_len / 2)
    return s3d.join(shaft, head)


def block(name, sx=25.4, sy=76.2, sz=25.4):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
