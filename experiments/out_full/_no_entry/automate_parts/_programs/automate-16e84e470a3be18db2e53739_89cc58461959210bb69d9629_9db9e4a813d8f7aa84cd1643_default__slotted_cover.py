import math

import sand3d as s3d


def slotted_cover_alone():
    b0 = slotted_cover_body()
    return s3d.assembly("slotted_cover_alone", b0)


def slotted_cover_body():
    return s3d.group(
        "slotted_cover_body",
        s3d.transform(slotted_cover("slotted_cover"), x=0, y=0, z=0.88, rx=0, ry=0, rz=0),
    )


def slotted_cover(
    name, width=3.6, length=13.4, height=1.75, sheet=0.2, slot_width=1.5, slot_length=6.0
):
    top_z = height / 2 - sheet / 2
    top = s3d.at(s3d.extrude("top", s3d.rect(width, length - sheet), sheet, both=True), z=top_z)
    opening = s3d.at(
        s3d.extrude("slot", s3d.rect(slot_width, slot_length), sheet + 1, both=True), z=top_z
    )
    s3d.cut(top, opening)
    drop = height - sheet
    flange = s3d.extrude("return", s3d.rect(width, sheet), drop)
    low_z = -height / 2
    left = s3d.at(s3d.copy(flange), y=-length / 2 + sheet / 2, z=low_z)
    right = s3d.at(flange, y=length / 2 - sheet / 2, z=low_z)
    return s3d.join(top, left, right)
