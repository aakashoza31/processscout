import math

import sand3d as s3d


def slotted_link_alone():
    b0 = slotted_link_body()
    return s3d.assembly("slotted_link_alone", b0)


def slotted_link_body():
    return s3d.group(
        "slotted_link_body",
        s3d.transform(slotted_link("slotted_link"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def slotted_link(name, width=10, thickness=2, length=25, bore_d=2, slot_pitch=8):
    end_pitch = length - width
    plate = s3d.extrude(name, s3d.slot(length, width), thickness, both=True)
    plate = s3d.at(plate, rz=90)
    plate = link_openings(plate, bore_d, slot_pitch, end_pitch / 2)
    return s3d.transform(plate, rx=90)


def link_openings(plate, diameter, slot_pitch, end_height):
    s3d.hole(plate, diameter, on=plate.face("top").move(y=-end_height))
    slot_frame = plate.face("top").move(y=end_height - slot_pitch / 2).turn(rz=90)
    return s3d.pocket(plate, s3d.slot(slot_pitch + diameter, diameter), on=slot_frame)
