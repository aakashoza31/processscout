import math

import sand3d as s3d


def eraser_actuator_alone():
    b0 = eraser_actuator_body()
    return s3d.assembly("eraser_actuator_alone", b0)


def eraser_actuator_body():
    return s3d.group(
        "eraser_actuator_body",
        s3d.transform(eraser_actuator("eraser_actuator"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def eraser_actuator(
    name,
    length=30.4,
    width=10.9,
    height=5,
    deck_t=2,
    end_t=1,
    shoulder_x=12.45,
    notch_x=11.45,
    tongue_w=3,
    end_w=6,
    corner_w=2,
):
    deck = s3d.at(s3d.extrude(name, s3d.rect(2 * notch_x, width), deck_t), z=height / 2 - deck_t)
    wing = s3d.at(
        s3d.extrude("corner feet", s3d.rect(shoulder_x - notch_x, corner_w), height),
        on=s3d.grid(2, 2, shoulder_x + notch_x, width - corner_w),
        z=-height / 2,
    )
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(length / 2 - notch_x, tongue_w), deck_t),
        on=s3d.grid(2, 1, length / 2 + notch_x),
        z=height / 2 - deck_t,
    )
    end = end_support(length / 2, end_t, end_w, tongue_w, height)
    opposite = s3d.transform(s3d.copy(end), mirror="x")
    return s3d.join(deck, wing, tongue, end, opposite)


def end_support(end_x, thickness, width, crest, height):
    bevel = (width - crest) / 2
    profile = s3d.poly(
        [
            (-width / 2, -height / 2),
            (width / 2, -height / 2),
            (width / 2, height / 2 - bevel),
            (crest / 2, height / 2),
            (-crest / 2, height / 2),
            (-width / 2, height / 2 - bevel),
        ]
    )
    frame = s3d.Frame((end_x - thickness, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    return s3d.extrude("end support", profile, thickness, on=frame)
