import math

import sand3d as s3d


def sump_plate_alone():
    b0 = sump_plate_body()
    return s3d.assembly("sump_plate_alone", b0)


def sump_plate_body():
    return s3d.group(
        "sump_plate_body",
        s3d.transform(sump_plate("sump_plate"), x=0, y=0, z=15.88, rx=0, ry=0, rz=0),
    )


def sump_plate(name, diameter=774.7, thickness=31.75, bore_d=203.2):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, bore_d)
    make_edge_slots(plate, diameter, thickness)
    return plate


def make_edge_slots(plate, diameter, slot_d):
    radius = diameter / 2
    end_x = radius - slot_d
    end_circles = s3d.at(s3d.cylinder("slot_end", slot_d, slot_d), x=end_x, z=-slot_d / 2)
    other_end = s3d.transform(s3d.copy(end_circles), mirror="x")
    outward = s3d.at(
        s3d.box("slot_opening", slot_d, slot_d, slot_d), x=radius - slot_d / 2, z=-slot_d / 2
    )
    other_opening = s3d.transform(s3d.copy(outward), mirror="x")
    s3d.cut(plate, end_circles, other_end, outward, other_opening)
