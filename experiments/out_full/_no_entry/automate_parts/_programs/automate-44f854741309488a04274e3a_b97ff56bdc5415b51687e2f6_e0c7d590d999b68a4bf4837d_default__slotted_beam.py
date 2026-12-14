import math

import sand3d as s3d


def slotted_beam_alone():
    b0 = slotted_beam_body()
    return s3d.assembly("slotted_beam_alone", b0)


def slotted_beam_body():
    return s3d.group(
        "slotted_beam_body",
        s3d.transform(slotted_beam("slotted_beam"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def slotted_beam(name, width=30, length=161.28, thick=2):
    half = length / 2
    shoulder = half - 32
    outline = s3d.poly(
        [
            (-width / 2, -half),
            (width / 2, -half),
            (width / 2, shoulder),
            (0, half),
            (-width / 2, shoulder),
        ]
    )
    plate = s3d.extrude(name, outline, thick, both=True)
    tool = s3d.extrude("slot_tool", s3d.slot(20, 4), thick + 2, both=True)
    slots = s3d.at(tool, on=s3d.grid(1, 2, 0, length / 2 - 10.64))
    s3d.cut(plate, slots)
    return plate
