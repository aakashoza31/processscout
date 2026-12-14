import math

import sand3d as s3d


def slotted_mounting_plate_alone():
    b0 = slotted_mounting_plate_body()
    return s3d.assembly("slotted_mounting_plate_alone", b0)


def slotted_mounting_plate_body():
    return s3d.group(
        "slotted_mounting_plate_body",
        s3d.transform(
            slotted_mounting_plate("slotted_mounting_plate"), x=0, y=0, z=2.54, rx=0, ry=0, rz=0
        ),
    )


def slotted_mounting_plate(name, w=41.91, d=25.4, t=5.08, opening=9.86):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    cutter = s3d.extrude("square_opening", s3d.rect(opening, opening), t + 2, both=True)
    s3d.cut(plate, cutter)
    return plate
