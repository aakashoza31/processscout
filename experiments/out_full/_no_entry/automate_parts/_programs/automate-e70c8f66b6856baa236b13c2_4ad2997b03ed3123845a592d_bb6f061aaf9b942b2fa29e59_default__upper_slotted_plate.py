import math

import sand3d as s3d


def upper_slotted_plate_alone():
    b0 = upper_slotted_plate_body()
    return s3d.assembly("upper_slotted_plate_alone", b0)


def upper_slotted_plate_body():
    return s3d.group(
        "upper_slotted_plate_body",
        s3d.transform(
            upper_slotted_plate("upper_slotted_plate"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0
        ),
    )


def upper_slotted_plate(name, w=790.4, d=622.55, t=15):
    half = w / 2
    outline = s3d.poly(
        [
            (-half * 0.36, -0.50 * d),
            (-half * 0.52, -0.45 * d),
            (-half, 0.28 * d),
            (-half, 0.39 * d),
            (-half * 0.77, 0.48 * d),
            (-half * 0.12, 0.35 * d),
            (0, 0.32 * d),
            (half * 0.12, 0.35 * d),
            (half * 0.77, 0.48 * d),
            (half, 0.39 * d),
            (half, 0.28 * d),
            (half * 0.52, -0.45 * d),
            (half * 0.36, -0.50 * d),
            (half * 0.24, -0.40 * d),
            (0, -0.43 * d),
            (-half * 0.24, -0.40 * d),
        ],
        fillet=30,
    )
    plate = s3d.extrude(name, outline, t, both=True)
    slots = s3d.at(
        s3d.extrude("slot_tool", s3d.slot(w * 0.29, 24), t + 2, both=True),
        on=s3d.grid(2, 1, w * 0.49).move(y=d * 0.20),
    )
    plate = s3d.cut(plate, slots)
    plate = s3d.hole(plate, 10, on=s3d.grid(2, 4, 100, 140))
    return plate
