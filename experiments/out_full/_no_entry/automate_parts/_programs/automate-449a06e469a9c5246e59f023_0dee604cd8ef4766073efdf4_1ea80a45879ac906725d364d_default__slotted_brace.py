import math

import sand3d as s3d


def slotted_brace_alone():
    b0 = slotted_brace_body()
    return s3d.assembly("slotted_brace_alone", b0)


def slotted_brace_body():
    return s3d.group(
        "slotted_brace_body",
        s3d.transform(slotted_brace("slotted_brace"), x=0, y=0, z=19, rx=0, ry=0, rz=0),
    )


def slotted_brace(name, length=1905, width=89, height=38):
    rail = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    return rail
