import math

import sand3d as s3d


def slotted_bracket_alone():
    b0 = slotted_bracket_body()
    return s3d.assembly("slotted_bracket_alone", b0)


def slotted_bracket_body():
    return s3d.group(
        "slotted_bracket_body",
        s3d.transform(slotted_bracket("slotted_bracket"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def slotted_bracket(name, w=101.6, t=3.05, h=25.4):
    plate = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    plate = s3d.transform(plate, rx=90)
    tool = s3d.extrude("slot_tool", s3d.slot(86.3, 11.61), t + 2, both=True)
    tool = s3d.transform(tool, x=0.15, z=-0.4, rx=90)
    s3d.cut(plate, tool)
    return plate
