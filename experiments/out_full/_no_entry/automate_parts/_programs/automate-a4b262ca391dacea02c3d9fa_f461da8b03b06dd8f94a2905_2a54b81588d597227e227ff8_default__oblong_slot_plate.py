import math

import sand3d as s3d


def oblong_slot_plate_alone():
    b0 = oblong_slot_plate_body()
    return s3d.assembly("oblong_slot_plate_alone", b0)


def oblong_slot_plate_body():
    return s3d.group(
        "oblong_slot_plate_body",
        s3d.transform(oblong_slot_plate("oblong_slot_plate"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def oblong_slot_plate(name, length=342.5, width=72, thickness=6, bore_d=35, bore_spacing=45):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    slot = s3d.extrude(
        "oblong_opening", s3d.slot(bore_spacing + bore_d, bore_d), thickness + 2, both=True
    )
    square = s3d.extrude("square_opening", s3d.rect(10, 10), thickness + 2, both=True)
    slit = s3d.extrude("slit_opening", s3d.rect(20, 4), thickness + 2, both=True)
    s3d.cut(plate, slot, s3d.at(square, x=-110, y=5), s3d.at(slit, x=-110, y=-17))
    return plate
