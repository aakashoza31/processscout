import math

import sand3d as s3d


def support_arm_alone():
    b0 = support_arm_body()
    return s3d.assembly("support_arm_alone", b0)


def support_arm_body():
    return s3d.group(
        "support_arm_body",
        s3d.transform(support_arm("support_arm"), x=0, y=0, z=127.44, rx=0, ry=0, rz=0),
    )


def support_arm(name, width=44, thickness=18, height=254.89, large_bore=21, small_bore=10):
    half = width / 2
    bottom = -height / 2
    top = height / 2
    profile = s3d.poly(
        [
            (-half, bottom),
            (half, bottom),
            (half, top - 10),
            (12, top),
            (-12, top - 10),
            (-half, top - 20),
        ]
    )
    arm = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90)
    s3d.hole(arm, large_bore, on=s3d.Frame((0, 0, bottom + 15), normal=(0, 1, 0)))
    s3d.hole(arm, small_bore, on=s3d.Frame((0, 0, bottom + 40), normal=(0, 1, 0)))
    return arm
