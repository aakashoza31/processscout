import math

import sand3d as s3d


def conduit_elbow_alone():
    b0 = conduit_elbow_body()
    return s3d.assembly("conduit_elbow_alone", b0)


def conduit_elbow_body():
    return s3d.group(
        "conduit_elbow_body",
        s3d.transform(conduit_elbow("conduit_elbow"), x=0, y=0, z=36.19, rx=0, ry=0, rz=0),
    )


def conduit_elbow(
    name,
    width=32,
    span=84.38,
    height=72.38,
    bend=25,
    bore=4.3,
    bore_pitch=16,
    bore_depth=15,
    slot_width=7.16,
    slot_height=3.4,
    slot_inset=5,
    end_chamfer=2,
    datum=3.38,
):
    y_end = -span / 2
    y_axis = span / 2 - width / 2 - datum
    z_top = height / 2
    z_axis = -height / 2 + width / 2 + datum
    part = s3d.wire(
        name, [(0, y_end, z_axis), (0, y_axis, z_axis), (0, y_axis, z_top)], width, fillet=bend
    )
    part = s3d.chamfer(part, end_chamfer, edges="start", angle=45)
    return mounting_features(
        part,
        bore,
        bore_pitch,
        bore_depth,
        slot_width,
        slot_height,
        slot_inset,
        width,
        y_axis,
        z_top,
    )


def mounting_features(part, diameter, pitch, depth, slot_width, slot_height, inset, width, y, z):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, y, z)))
    part = s3d.hole(part, diameter, depth=depth, on=frames)
    tool = s3d.extrude("nut_slot", s3d.rect(slot_width, width / 2), slot_height)
    tool = s3d.at(tool, y=(pitch - slot_width) / 2 + width / 4, z=z - inset - slot_height)
    other = s3d.transform(s3d.copy(tool), mirror="y")
    tool = s3d.transform(tool, y=y)
    other = s3d.transform(other, y=y)
    return s3d.cut(part, tool, other)
