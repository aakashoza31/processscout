import math

import sand3d as s3d


def slotted_cover_plate_alone():
    b0 = slotted_cover_plate_body()
    return s3d.assembly("slotted_cover_plate_alone", b0)


def slotted_cover_plate_body():
    return s3d.group(
        "slotted_cover_plate_body",
        s3d.transform(slotted_cover_plate("slotted_cover_plate"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def slotted_cover_plate(name, length=342.5, width=100, thickness=6):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    cut_slots(plate, length, width, thickness)
    return plate


def cut_slots(plate, length, width, thickness):
    small = s3d.extrude("small_slot", s3d.rect(32, 20), thickness + 2, both=True)
    large = s3d.extrude("large_slot", s3d.rect(84, 20), thickness + 2, both=True)
    small = s3d.at(small, x=-length * 0.34, y=width * 0.25)
    large = s3d.at(large, x=0, y=-width * 0.21)
    s3d.cut(plate, small, large)
