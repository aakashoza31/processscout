import math

import sand3d as s3d


def crank_arm_alone():
    b0 = crank_arm_body()
    return s3d.assembly("crank_arm_alone", b0)


def crank_arm_body():
    return s3d.group(
        "crank_arm_body",
        s3d.transform(crank_arm("crank_arm"), x=0, y=0, z=2.42, rx=0, ry=0, rz=0),
    )


def crank_arm(
    name,
    w=147.57,
    d=88.9,
    t=4.83,
    hub_d=88.9,
    bore_d=43.18,
    bolt_r=34.16,
    small_d=4.04,
    large_d=5.08,
    arm_w=19.05,
):
    hub_x = 29.34
    hub = s3d.at(s3d.extrude(name, s3d.circle(hub_d), t, both=True), x=hub_x)
    arm_len = w - hub_x - hub_d / 2
    arm = s3d.at(
        s3d.extrude(name, s3d.rect(arm_len, arm_w, r=arm_w / 4), t, both=True), x=-(w - arm_len) / 2
    )
    s3d.join(hub, arm)
    s3d.hole(hub, bore_d, on=(hub_x, 0))
    s3d.hole(hub, small_d, on=s3d.ring(4, bolt_r).move(x=hub_x))
    s3d.hole(hub, large_d, on=s3d.ring(4, 34.92).move(x=hub_x))
    return hub
