import math

import sand3d as s3d


def enclosure_side_panel_alone():
    b0 = enclosure_side_panel_body()
    return s3d.assembly("enclosure_side_panel_alone", b0)


def enclosure_side_panel_body():
    return s3d.group(
        "enclosure_side_panel_body",
        s3d.transform(
            enclosure_side_panel("enclosure_side_panel"), x=0, y=0, z=161, rx=0, ry=0, rz=0
        ),
    )


def enclosure_side_panel(
    name, width=322, depth=36, height=322, corner=36, rail=9, bore=4.5, slot_pitch=6
):
    span = width - 2 * corner
    core = s3d.extrude(name, s3d.rect(width - 2 * corner, depth), height, both=True)
    side = s3d.at(
        s3d.extrude("side", s3d.rect(corner, depth), height - 2 * corner, both=True),
        x=(width - corner) / 2,
    )
    s3d.join(core, side, s3d.transform(s3d.copy(side), mirror="x"))
    # Female tracks on the two broad faces of each peripheral rail.
    face_tracks(core, width, depth, span, rail, bore, slot_pitch)
    # Turn the same machining through a right angle for the horizontal rails.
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
        s3d.hole(
            ob, bore, on=s3d.grid(2, 2, 2 * center, depth - rail - bore).move(x=shift), depth=span
        )
    return ob


def edge_socket(ob, width, span, rail, bore, pitch):
    center = width / 2 - rail + bore / 2
    tool = s3d.at(
        s3d.extrude("socket_mouth", s3d.rect(rail, pitch), span, both=True), x=width / 2 - rail / 2
    )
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
    lip = s3d.at(
        s3d.extrude("tongue_lip", s3d.rect(bore, pitch + bore), span, both=True),
        x=-width / 2 + bore / 2,
    )
    s3d.join(ob, lip)
    return ob
