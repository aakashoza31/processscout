import math

import sand3d as s3d


def pivot_arm_alone():
    b0 = pivot_arm_body()
    return s3d.assembly("pivot_arm_alone", b0)


def pivot_arm_body():
    return s3d.group(
        "pivot_arm_body",
        s3d.transform(pivot_arm("pivot_arm"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def pivot_arm(name, w=12.7, d=3.81, h=38.1, bore_d=6.35):
    arm = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(arm, bore_d, on=s3d.Frame((0, 0, -h * 0.4), normal=(0, -1, 0)))
    return arm
