import math

import sand3d as s3d


def slotted_lever_alone():
    b0 = slotted_lever_body()
    return s3d.assembly("slotted_lever_alone", b0)


def slotted_lever_body():
    return s3d.group(
        "slotted_lever_body",
        s3d.transform(slotted_lever("slotted_lever"), x=0, y=0, z=1.27, rx=0, ry=0, rz=0),
    )


def slotted_lever(
    name,
    length=203.2,
    width=25.4,
    thickness=2.54,
    bore=6.35,
    end_x=71.91,
    outer_x=93.29,
    offset_y=5.08,
):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    dx = outer_x - end_x
    dy = 2 * offset_y
    slot_length = math.sqrt(dx * dx + dy * dy) + bore
    angle = math.degrees(math.atan2(dy, dx))
    profile = s3d.slot(slot_length, bore)
    tool = s3d.extrude("slot_tool", profile, thickness * 2, both=True)
    first = s3d.at(s3d.copy(tool), x=(end_x + outer_x) / 2, y=0, rz=angle)
    second = s3d.at(s3d.copy(tool), x=-(end_x + outer_x) / 2, y=0, rz=-angle)
    s3d.cut(plate, first, second)
    return plate
