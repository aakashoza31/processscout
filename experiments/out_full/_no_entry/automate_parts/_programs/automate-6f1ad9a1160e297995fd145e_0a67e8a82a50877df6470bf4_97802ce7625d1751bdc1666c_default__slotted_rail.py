import math

import sand3d as s3d


def slotted_rail_alone():
    b0 = slotted_rail_body()
    return s3d.assembly("slotted_rail_alone", b0)


def slotted_rail_body():
    return s3d.group(
        "slotted_rail_body",
        s3d.transform(slotted_rail("slotted_rail"), x=0, y=0, z=345, rx=0, ry=0, rz=0),
    )


def slotted_rail(name, w=20, d=40, length=690):
    rail = s3d.extrude(name, s3d.rect(w, d), length, both=True)
    bore = s3d.cylinder("bore", 5, w)
    bore = s3d.at(bore, rx=90, y=10)
    s3d.hole(rail, 5, depth=w, on=[(0, 10, -225), (0, 10, -75), (0, 10, 75), (0, 10, 225)])
    # Open slots across the narrow end faces
    s3d.cut(
        rail,
        s3d.at(s3d.extrude("end_slot", s3d.rect(8, 20), 10), z=340),
        s3d.at(s3d.extrude("end_slot", s3d.rect(8, 20), 10), z=-350),
    )
    return rail
