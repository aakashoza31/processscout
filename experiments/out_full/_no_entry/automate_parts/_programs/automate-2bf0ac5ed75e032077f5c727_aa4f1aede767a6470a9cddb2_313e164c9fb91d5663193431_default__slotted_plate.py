import math

import sand3d as s3d


def slotted_plate_alone():
    b0 = slotted_plate_body()
    return s3d.assembly("slotted_plate_alone", b0)


def slotted_plate_body():
    return s3d.group(
        "slotted_plate_body",
        s3d.transform(slotted_plate("slotted_plate"), x=0, y=0, z=1.75, rx=0, ry=0, rz=0),
    )


def slotted_plate(name, w=53.89, d=23.14, t=3.5, end_l=-21.26, end_r=20.68, slot_d=4, slot_y=0.52):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    slot_length = end_r - end_l + slot_d
    slot_profile = s3d.at(s3d.slot(slot_length, slot_d), x=(end_l + end_r) / 2, y=slot_y)
    cutter = s3d.extrude("slot_tool", slot_profile, t + 2, both=True)
    s3d.cut(plate, cutter)
    return plate
