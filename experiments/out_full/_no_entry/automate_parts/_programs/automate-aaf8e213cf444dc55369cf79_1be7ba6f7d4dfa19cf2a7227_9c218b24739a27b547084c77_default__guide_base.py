import math

import sand3d as s3d


def guide_base_alone():
    b0 = guide_base_body()
    return s3d.assembly("guide_base_alone", b0)


def guide_base_body():
    return s3d.group(
        "guide_base_body",
        s3d.transform(guide_base("guide_base"), x=0, y=0, z=16.14, rx=0, ry=0, rz=0),
    )


def guide_base(
    name,
    w=154.02,
    d=100,
    h=32.28,
    slot_outer=42.38,
    slot_inner=16.53,
    lip=5,
    slot_step=6,
    shoulder_z=-2.12,
    foot_half=57.51,
    bore_d=6,
    bore_pitch=16.12,
    bore_z=1.92,
):
    top = h / 2
    ledge = top - slot_step
    floor = ledge - slot_step
    neck = foot_half - (top + shoulder_z)
    outline = [
        (-w / 2, top),
        (-slot_outer + lip, top),
        (-slot_outer + lip, ledge),
        (-slot_outer, ledge),
        (-slot_outer, floor),
        (-slot_inner, floor),
        (-slot_inner, ledge),
        (-slot_inner - lip, ledge),
        (-slot_inner - lip, top),
        (0, top),
        (0, -top),
        (-foot_half, -top),
        (-neck, shoulder_z),
        (-w / 2, shoulder_z),
    ]
    half = s3d.extrude(name, s3d.poly(outline), d, both=True)
    half = s3d.at(half, rx=90)
    body = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    drill_guides(body, d, bore_d, bore_pitch, bore_z)
    return body


def drill_guides(body, length, diameter, pitch, height):
    frame = s3d.Frame((0, -length / 2, height), normal=(0, -1, 0))
    s3d.hole(body, diameter, on=s3d.grid(2, 1, pitch, on=frame))
