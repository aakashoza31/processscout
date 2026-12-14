import math

import sand3d as s3d


def crank_arm_alone():
    b0 = crank_arm_body()
    return s3d.assembly("crank_arm_alone", b0)


def crank_arm_body():
    return s3d.group(
        "crank_arm_body",
        s3d.transform(crank_arm("crank_arm"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def crank_arm(name, thickness=12.7, length=88.9, height=38.1, bore_d=25.4, bore_y=25.4):
    arm = s3d.extrude(name, s3d.rect(height, length, r=bore_d / 2), thickness, both=True)
    arm = s3d.at(arm, ry=90)
    crank_bore(arm, bore_d, bore_y)
    return arm


def crank_bore(arm, diameter, offset):
    return s3d.hole(arm, diameter, on=s3d.Frame((0, offset, 0), normal=(1, 0, 0)))
