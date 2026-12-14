import math

import sand3d as s3d


def slotted_arm_alone():
    b0 = slotted_arm_body()
    return s3d.assembly("slotted_arm_alone", b0)


def slotted_arm_body():
    return s3d.group(
        "slotted_arm_body",
        s3d.transform(slotted_arm("slotted_arm"), x=0, y=0, z=43.81, rx=0, ry=0, rz=0),
    )


def slotted_arm(name, length=253.47, thickness=3.175, height=87.63):
    half = length / 2
    outline = s3d.poly(
        [(-half, 0), (-half, height), (half, height), (half, height / 2), (-half + 12.7, 0)]
    )
    arm = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90, z=-height / 2)
    window = s3d.poly([(-114.04, 14), (-114.04, 75), (37.84, 75), (37.84, 45)])
    tool = s3d.at(s3d.extrude("window", window, thickness * 2, both=True), rx=90, z=-height / 2)
    slot = s3d.at(
        s3d.extrude("slot", s3d.slot(50, 6.35), thickness * 2, both=True),
        x=88.635,
        rx=90,
        z=56 - height / 2,
    )
    s3d.cut(arm, tool, slot)
    return arm
