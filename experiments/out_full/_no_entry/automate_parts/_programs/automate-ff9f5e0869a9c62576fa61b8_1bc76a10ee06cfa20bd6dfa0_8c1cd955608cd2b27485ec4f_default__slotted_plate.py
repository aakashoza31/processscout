import math

import sand3d as s3d


def slotted_plate_alone():
    b0 = slotted_plate_body()
    return s3d.assembly("slotted_plate_alone", b0)


def slotted_plate_body():
    return s3d.group(
        "slotted_plate_body",
        s3d.transform(slotted_plate("slotted_plate"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def slotted_plate(name, w=200, t=10, h=100):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    cutter = s3d.extrude("slot_tool", s3d.slot(40, 11), t, both=True)
    cutter = s3d.at(cutter, x=70, rx=90)
    tools = s3d.at(cutter, on=s3d.grid(1, 3, 0, 30))
    return s3d.cut(plate, tools)
