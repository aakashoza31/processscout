import math

import sand3d as s3d


def operating_lever_alone():
    b0 = operating_lever_body()
    return s3d.assembly("operating_lever_alone", b0)


def operating_lever_body():
    return s3d.group(
        "operating_lever_body",
        s3d.transform(operating_lever("operating_lever"), x=0, y=0, z=47.38, rx=0, ry=0, rz=0),
    )


def operating_lever(
    name,
    thickness=6,
    span=94.75,
    head_d=11.6,
    head_c=41.58,
    pivot_c=43.62,
    bore_d=3.1,
    slot_outer=14.65,
    slot_inner=8.45,
    slot_sweep=56.6,
):
    radius = head_d / 2
    corner = radius / math.sqrt(2)
    tail = -span / 2
    plane = s3d.Frame((-thickness / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    outline = s3d.poly(
        [
            (tail, tail + 2 * corner),
            (head_c - corner, head_c + corner),
            s3d.arc(center=(head_c, head_c), r=radius, start=135, end=-45),
            (tail + 2 * corner, tail),
        ]
    )
    arm = s3d.extrude(name, outline, thickness * 2 / 3, on=plane.offset(thickness / 3))
    head_frame = s3d.Frame((-thickness / 2, head_c, head_c), normal=(1, 0, 0), up=(0, 0, 1))
    head = s3d.extrude("head", s3d.circle(head_d), thickness, on=head_frame)
    arm = s3d.join(arm, head)
    arm = pivot_hole(arm, bore_d, pivot_c)
    return curved_slot(arm, pivot_c, (slot_outer + slot_inner) / 4, bore_d, slot_sweep, thickness)


def pivot_hole(ob, diameter, center):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, center, center), normal=(1, 0, 0)))


def curved_slot(ob, center, radius, width, sweep, thickness):
    path = s3d.arc(center=(center, center), r=radius, start=225 - sweep / 2, end=225 + sweep / 2)
    frame = s3d.Frame((-thickness / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    tool = s3d.extrude("slot", s3d.stroke(path, width), thickness, on=frame)
    return s3d.cut(ob, tool)
