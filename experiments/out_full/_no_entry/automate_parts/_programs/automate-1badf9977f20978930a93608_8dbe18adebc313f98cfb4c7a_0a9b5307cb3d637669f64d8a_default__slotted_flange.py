import math

import sand3d as s3d


def slotted_flange_alone():
    b0 = slotted_flange_body()
    return s3d.assembly("slotted_flange_alone", b0)


def slotted_flange_body():
    return s3d.group(
        "slotted_flange_body",
        s3d.transform(slotted_flange("slotted_flange"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def slotted_flange(name, diameter=228.6, thickness=19.05, slot_width=38.1, slot_inner=78.74):
    radius = diameter / 2
    slot_length = radius - slot_inner + 2
    slot_center = (radius + slot_inner) / 2
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    cutter = s3d.at(
        s3d.extrude("notch", s3d.rect(slot_width, slot_length), thickness + 2, both=True),
        y=slot_center,
    )
    bottom = s3d.transform(s3d.copy(cutter), rz=180)
    left = s3d.transform(s3d.copy(cutter), rz=90)
    right = s3d.transform(s3d.copy(cutter), rz=270)
    s3d.cut(plate, cutter, bottom, left, right)
    return plate
