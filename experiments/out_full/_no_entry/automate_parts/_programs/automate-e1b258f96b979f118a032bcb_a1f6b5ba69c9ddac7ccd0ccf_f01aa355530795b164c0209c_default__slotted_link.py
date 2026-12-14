import math

import sand3d as s3d


def slotted_link_alone():
    b0 = slotted_link_body()
    return s3d.assembly("slotted_link_alone", b0)


def slotted_link_body():
    return s3d.group(
        "slotted_link_body",
        s3d.transform(slotted_link("slotted_link"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def slotted_link(name, length=130, width=30, thickness=20, slot_d=10, slot_travel=16):
    plate_h = thickness / 2
    end_pitch = length - width
    plate = s3d.extrude(name, s3d.slot(length, width), plate_h)
    plate = link_slots(plate, slot_d, slot_travel, end_pitch - slot_travel)
    pin = s3d.at(s3d.cylinder("pin", slot_d, plate_h), z=-plate_h)
    return s3d.join(plate, pin)


def link_slots(plate, diameter, travel, pitch):
    return s3d.pocket(
        plate, s3d.slot(travel + diameter, diameter), on=s3d.grid(2, 1, pitch, on=plate.face("top"))
    )
