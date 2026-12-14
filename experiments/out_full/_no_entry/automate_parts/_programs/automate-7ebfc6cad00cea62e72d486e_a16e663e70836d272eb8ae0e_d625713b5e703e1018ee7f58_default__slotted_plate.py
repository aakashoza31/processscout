import math

import sand3d as s3d


def slotted_plate_alone():
    b0 = slotted_plate_body()
    return s3d.assembly("slotted_plate_alone", b0)


def slotted_plate_body():
    return s3d.group(
        "slotted_plate_body",
        s3d.transform(slotted_plate("slotted_plate"), x=0, y=0, z=100, rx=0, ry=0, rz=0),
    )


def slotted_plate(name, w=200, t=18, h=200, slot_d=6.5):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    tool = s3d.at(s3d.extrude("slot_tool", s3d.slot(120, slot_d), t, both=True), rx=90, z=-40)
    s3d.cut(plate, tool)
    return plate
