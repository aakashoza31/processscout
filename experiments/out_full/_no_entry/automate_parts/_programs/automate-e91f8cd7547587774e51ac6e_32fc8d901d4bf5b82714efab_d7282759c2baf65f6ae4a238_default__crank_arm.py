import math

import sand3d as s3d


def crank_arm_alone():
    b0 = crank_arm_body()
    return s3d.assembly("crank_arm_alone", b0)


def crank_arm_body():
    return s3d.group(
        "crank_arm_body",
        s3d.transform(crank_arm("crank_arm"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def crank_arm(name, width=24.47, length=116.64, thick=6.35, shank_w=13.11, bore_d=12.7):
    hub_y = 18.26
    shank = s3d.extrude("shank", s3d.rect(shank_w, length), thick, both=True)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(width), thick, both=True), y=hub_y)
    arm = s3d.join(shank, hub)
    s3d.hole(arm, bore_d, on=s3d.local(arm, y=hub_y))
    return arm
