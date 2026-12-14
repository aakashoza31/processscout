import math

import sand3d as s3d


def lower_slotted_plate_alone():
    b0 = lower_slotted_plate_body()
    return s3d.assembly("lower_slotted_plate_alone", b0)


def lower_slotted_plate_body():
    return s3d.group(
        "lower_slotted_plate_body",
        s3d.transform(
            lower_slotted_plate("lower_slotted_plate"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0
        ),
    )


def lower_slotted_plate(name, w=784.1, d=615.9, t=15, hole_d=10, slot_l=240, slot_w=16):
    outline = s3d.poly(
        [
            (-w / 2, d * 0.36),
            (-w * 0.42, d / 2),
            (-w * 0.06, d * 0.37),
            (0, d * 0.35),
            (w * 0.06, d * 0.37),
            (w * 0.42, d / 2),
            (w / 2, d * 0.36),
            (w / 2, d * 0.25),
            (w * 0.28, -d * 0.39),
            (w * 0.20, -d * 0.49),
            (w * 0.12, -d * 0.40),
            (0, -d * 0.38),
            (-w * 0.12, -d * 0.40),
            (-w * 0.20, -d * 0.49),
            (-w * 0.28, -d * 0.39),
            (-w / 2, d * 0.25),
        ],
        fillet=25,
    )
    plate = s3d.extrude(name, outline, t, both=True)
    s3d.hole(
        plate,
        hole_d,
        on=[
            (-47, 190),
            (47, 190),
            (-47, 40),
            (47, 40),
            (-47, -25),
            (47, -25),
            (-47, -215),
            (47, -215),
        ],
    )
    left = s3d.at(
        s3d.extrude("slot tool", s3d.slot(slot_l, slot_w), t + 2, both=True), x=-190, y=130
    )
    right = s3d.at(
        s3d.extrude("slot tool", s3d.slot(slot_l, slot_w), t + 2, both=True), x=190, y=130
    )
    s3d.cut(plate, left, right)
    return plate
