import math

import sand3d as s3d


def barrel_pin_alone():
    b0 = barrel_pin_body()
    return s3d.assembly("barrel_pin_alone", b0)


def barrel_pin_body():
    return s3d.group(
        "barrel_pin_body",
        s3d.transform(barrel_pin("barrel_pin"), x=0, y=0, z=15.13, rx=0, ry=0, rz=0),
    )


def barrel_pin(name, length=60, width=24.24, height=30.27):
    shaft_d = 9
    flange_d = 25.11
    flange_t = 2
    shaft_len = length - 14.5
    bore_d = 5.6
    tube = s3d.at(
        s3d.extrude("tube", s3d.circle(shaft_d), shaft_len, both=True), rx=90, z=2.91, y=5.75
    )
    flange_round = s3d.at(
        s3d.extrude("flange_round", s3d.circle(flange_d), flange_t, both=True), rx=90, z=2.59, y=-18
    )
    flange_tail = s3d.at(
        s3d.extrude("flange_tail", s3d.rect(width, 12.59), flange_t, both=True),
        rx=90,
        y=-18,
        z=-8.855,
    )
    rear = s3d.at(
        s3d.extrude("rear_stub", s3d.circle(shaft_d), 11, both=True), rx=90, y=-24.5, z=2.91
    )
    plate = s3d.at(
        s3d.extrude("end_plate", s3d.rect(9, 18), 1.5, both=True), rx=90, y=29.25, z=2.91
    )
    part = s3d.join(tube, flange_round, flange_tail, rear, plate)
    bore = s3d.at(
        s3d.extrude("bore_tool", s3d.circle(bore_d), length, both=True), rx=90, y=0, z=2.91
    )
    s3d.cut(part, bore)
    return part
