import math

import sand3d as s3d


def slotted_bushing_alone():
    b0 = slotted_bushing_body()
    return s3d.assembly("slotted_bushing_alone", b0)


def slotted_bushing_body():
    return s3d.group(
        "slotted_bushing_body",
        s3d.transform(slotted_bushing("slotted_bushing"), x=0, y=0, z=67.31, rx=0, ry=0, rz=0),
    )


def slotted_bushing(name, outer_d=134.62, length=152.4, bore_d=114.3):
    sleeve = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    sleeve = s3d.at(sleeve, rx=90)
    core = s3d.extrude("core", s3d.circle(bore_d), length + 2, both=True)
    core = s3d.at(core, rx=90)
    s3d.cut(sleeve, core)
    holes = s3d.ring(
        4, 55.4, start=-95, angle=190, on=s3d.Frame((0.39, -15.3, 29.9), normal=(0, 1, 0))
    )
    s3d.hole(sleeve, 19.05, depth=14, on=holes)
    return sleeve
