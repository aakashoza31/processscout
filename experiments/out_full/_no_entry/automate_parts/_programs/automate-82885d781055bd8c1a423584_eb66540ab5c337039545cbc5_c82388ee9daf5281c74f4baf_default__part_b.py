import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def part_b(name, length=120.02, width=60, thickness=10, tab_length=20, pin_d=5, bore_d=4.9):
    spine_length = length - thickness
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(spine_length, width / 2), thickness, both=True), x=-thickness / 2
    )
    left_x = -length / 2 + tab_length + tab_length / 2
    right_x = length / 2 - thickness - tab_length / 2
    left = s3d.at(
        s3d.extrude("left_tab", s3d.rect(tab_length, width), thickness, both=True), x=left_x
    )
    right = s3d.at(
        s3d.extrude("right_tab", s3d.rect(tab_length, width), thickness, both=True), x=right_x
    )
    plate = s3d.join(plate, left, right)
    return add_sleeve(plate, length / 2, width / 2 - thickness, thickness, pin_d, bore_d)


def add_sleeve(plate, tip_x, y, length, diameter, bore):
    sleeve = s3d.extrude("sleeve", s3d.circle(diameter), length, both=True)
    sleeve = s3d.at(sleeve, x=tip_x - length / 2, y=y, ry=90)
    plate = s3d.join(plate, sleeve)
    return s3d.hole(plate, bore, depth=length, on=s3d.Frame((tip_x, y, 0), normal=(1, 0, 0)))
