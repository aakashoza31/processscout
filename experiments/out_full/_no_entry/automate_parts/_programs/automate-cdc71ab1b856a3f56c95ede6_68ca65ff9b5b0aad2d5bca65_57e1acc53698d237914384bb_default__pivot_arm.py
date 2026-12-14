import math

import sand3d as s3d


def pivot_arm_alone():
    b0 = pivot_arm_body()
    return s3d.assembly("pivot_arm_alone", b0)


def pivot_arm_body():
    return s3d.group(
        "pivot_arm_body",
        s3d.transform(pivot_arm("pivot_arm"), x=0, y=0, z=47.5, rx=0, ry=0, rz=0),
    )


def pivot_arm(name, width=45, length=2600, height=95, bore_d=25):
    arm = s3d.extrude(name, s3d.slot(length, height), width, both=True)
    s3d.hole(arm, bore_d, on=(length / 2 - height / 2, 0))
    arm = s3d.at(arm, rx=90, rz=90)
    return arm
