import math

import sand3d as s3d


def slotted_wheel_alone():
    b0 = slotted_wheel_body()
    return s3d.assembly("slotted_wheel_alone", b0)


def slotted_wheel_body():
    return s3d.group(
        "slotted_wheel_body",
        s3d.transform(slotted_wheel("slotted_wheel"), x=0, y=0, z=14.96, rx=0, ry=0, rz=0),
    )


def slotted_wheel(name, thickness=8, diameter=30, bore_d=10):
    center_z = 0.04
    slot_width = 3
    slot_floor = 9.96
    wheel = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), ry=90, z=center_z)
    s3d.hole(wheel, bore_d, on=s3d.bbox(wheel, "+X"))
    slot = s3d.extrude("slot", s3d.rect(thickness, slot_width), diameter / 2 - slot_floor + 1)
    slot = s3d.at(slot, z=slot_floor)
    s3d.cut(wheel, slot)
    return wheel
