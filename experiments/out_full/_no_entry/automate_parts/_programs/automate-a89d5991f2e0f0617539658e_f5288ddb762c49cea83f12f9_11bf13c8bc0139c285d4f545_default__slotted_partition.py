import math

import sand3d as s3d


def slotted_partition_alone():
    b0 = slotted_partition_body()
    return s3d.assembly("slotted_partition_alone", b0)


def slotted_partition_body():
    return s3d.group(
        "slotted_partition_body",
        s3d.transform(slotted_partition("slotted_partition"), x=0, y=0, z=133.09, rx=0, ry=0, rz=0),
    )


def slotted_partition(name, w=250, t=3, h=266.19):
    panel = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    cut_slots(panel, w, h, t)
    panel = s3d.transform(panel, rx=90)
    return panel


def cut_slots(panel, w, h, t):
    tool = s3d.extrude("slot", s3d.slot(25, 5), t + 2, both=True)
    frames = s3d.grid(4, 9, 60, 24).move(y=-108).move(x=-90)
    tools = s3d.at(tool, on=frames)
    slit = s3d.extrude("slit", s3d.rect(5, 137), t + 2, both=True)
    slit = s3d.at(slit, x=0, y=-64.6)
    s3d.cut(panel, tools, slit)
