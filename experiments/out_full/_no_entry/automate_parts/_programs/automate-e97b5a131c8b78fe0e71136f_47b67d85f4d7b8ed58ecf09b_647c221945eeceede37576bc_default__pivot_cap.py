import math

import sand3d as s3d


def pivot_cap_alone():
    b0 = pivot_cap_body()
    return s3d.assembly("pivot_cap_alone", b0)


def pivot_cap_body():
    return s3d.group(
        "pivot_cap_body",
        s3d.transform(pivot_cap("pivot_cap"), x=0, y=0, z=2.42, rx=0, ry=0, rz=0),
    )


def pivot_cap(
    name,
    shaft_d=3.3,
    shaft_l=3,
    head_d=4.85,
    head_l=1,
    slot_w=1.2,
    slot_depth=0.6,
    slot_angle=26.5,
    shaft_x=0.02,
    shaft_z=-0.1,
):
    shaft = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True),
        rx=90,
        y=-head_l / 2,
        x=shaft_x,
        z=shaft_z,
    )
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_l, both=True), rx=90, y=shaft_l / 2)
    cap = s3d.join(shaft, head)
    return screwdriver_slot(cap, slot_w, head_d, slot_depth, (shaft_l + head_l) / 2, slot_angle)


def screwdriver_slot(cap, width, diameter, depth, face_y, angle):
    frame = s3d.Frame((0, face_y, 0), normal=(0, 1, 0)).turn(rz=angle)
    return s3d.pocket(cap, s3d.rect(width, diameter * 2), depth=depth, on=frame)
