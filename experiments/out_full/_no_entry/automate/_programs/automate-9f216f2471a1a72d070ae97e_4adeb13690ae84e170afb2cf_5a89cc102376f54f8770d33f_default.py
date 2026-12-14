import math
import sand3d as s3d


def square_panel_enclosure():
    fixed_side_panels = fixed_side_panels_body()
    left_side_panel = side_panel(fixed_side_panels, "left_side_panel", x=138.45, y=173.75, z=162.43)
    right_side_panel = side_panel(
        fixed_side_panels,
        "right_side_panel",
        x=-138.46,
        y=-173.76,
        z=161.01,
        rz=-90,
        piece_x=-18,
        piece_y=152,
        range=(0, 1.4),
    )
    return s3d.assembly("square_panel_enclosure", fixed_side_panels, left_side_panel, right_side_panel)


def side_panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=18, piece_y=-161, range=(-1.4, 0)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    panel = s3d.at(side_panel_body(f"{name}", x=piece_x, y=piece_y), on=frame)
    return s3d.joint(f"{name}_slide", panel, frame, kind="prismatic", range=range)


def fixed_side_panels_body():
    enclosure_side_panel_1 = s3d.transform(
        enclosure_side_panel("fixed_side_panels_enclosure_side_panel_1"), x=-156.46, y=-12.76, z=161.01, rz=-90
    )
    enclosure_side_panel_2 = s3d.transform(
        enclosure_side_panel("fixed_side_panels_enclosure_side_panel_2"), x=-13.55, y=155.75, z=162.43, ry=90
    )
    return s3d.group("fixed_side_panels", enclosure_side_panel_1, enclosure_side_panel_2)


def side_panel_body(name, x=18, y=-161):
    enclosure_side_panel_piece = s3d.transform(enclosure_side_panel(f"{name}_piece"), x=x, y=y, rz=90)
    return s3d.group(name, enclosure_side_panel_piece)


def enclosure_side_panel(name, width=322, depth=36, height=322, corner=36, rail=9, bore=4.5, slot_pitch=6):
    span = width - 2 * corner
    core = s3d.extrude(name, s3d.rect(width - 2 * corner, depth), height, both=True)
    side = s3d.at(
        s3d.extrude("side", s3d.rect(corner, depth), height - 2 * corner, both=True),
        x=(width - corner) / 2,
    )
    s3d.join(core, side, s3d.transform(s3d.copy(side), mirror="x"))
    face_tracks(core, width, depth, span, rail, bore, slot_pitch)
    s3d.transform(core, ry=90)
    face_tracks(core, height, depth, span, rail, bore, slot_pitch)
    s3d.transform(core, ry=-90)
    edge_socket(core, width, span, rail, bore, slot_pitch)
    s3d.transform(core, ry=90)
    edge_socket(core, height, span, rail, bore, slot_pitch)
    s3d.transform(core, ry=-90)
    edge_tongue(core, width, depth, span, rail, bore, slot_pitch)
    s3d.transform(core, ry=90)
    edge_tongue(core, height, depth, span, rail, bore, slot_pitch)
    s3d.transform(core, ry=-90)
    return core


def face_tracks(ob, width, depth, span, rail, bore, pitch):
    center = width / 2 - 2 * rail
    frames = s3d.grid(2, 2, 2 * center, depth - rail)
    cutter = s3d.extrude("slot_neck", s3d.rect(pitch, rail), span, both=True)
    s3d.cut(ob, s3d.at(cutter, on=frames))
    for shift in (-pitch / 2, pitch / 2):
        s3d.hole(ob, bore, on=s3d.grid(2, 2, 2 * center, depth - rail - bore).move(x=shift), depth=span)
    return ob


def edge_socket(ob, width, span, rail, bore, pitch):
    center = width / 2 - rail + bore / 2
    tool = s3d.at(s3d.extrude("socket_mouth", s3d.rect(rail, pitch), span, both=True), x=width / 2 - rail / 2)
    s3d.cut(ob, tool)
    s3d.hole(ob, bore, on=s3d.grid(1, 2, 0, pitch).move(x=center), depth=span)
    return ob


def edge_tongue(ob, width, depth, span, rail, bore, pitch):
    tool = s3d.at(
        s3d.extrude("tongue_shoulders", s3d.rect(rail, (depth - pitch) / 2), span, both=True),
        x=-width / 2 + rail / 2,
        y=(depth + pitch) / 4,
    )
    s3d.cut(ob, tool, s3d.transform(s3d.copy(tool), mirror="y"))
    lip = s3d.at(s3d.extrude("tongue_lip", s3d.rect(bore, pitch + bore), span, both=True), x=-width / 2 + bore / 2)
    s3d.join(ob, lip)
    return ob
