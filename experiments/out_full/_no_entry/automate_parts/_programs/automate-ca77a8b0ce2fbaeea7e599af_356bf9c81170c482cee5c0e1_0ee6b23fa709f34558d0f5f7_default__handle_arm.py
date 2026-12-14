import math

import sand3d as s3d


def handle_arm_alone():
    b0 = handle_arm_body()
    return s3d.assembly("handle_arm_alone", b0)


def handle_arm_body():
    return s3d.group(
        "handle_arm_body",
        s3d.transform(handle_arm("handle_arm"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def handle_arm(
    name, w=25.92, length=75.74, t=5, bore_d=4, stem_w=10, bend_y=7.2, angle=32, bore_y=0.23
):
    a = math.radians(angle)
    c = math.cos(a)
    sn = math.sin(a)
    left = -w / 2
    right = left + stem_w
    tip_x = w / 2
    tip_y = bend_y + (tip_x - right) * c / sn
    left_tip_x = tip_x - stem_w * c
    left_tip_y = tip_y + stem_w * sn
    left_bend_y = bend_y + stem_w * (1 - c) / sn
    outline = s3d.poly(
        [
            (left, -length / 2),
            (right, -length / 2),
            (right, bend_y),
            (tip_x, tip_y),
            (left_tip_x, left_tip_y),
            (left, left_bend_y),
        ]
    )
    arm = s3d.extrude(name, outline, t, both=True)
    arm = bevel_leg(arm, left, left_bend_y, t, sn, c)
    s3d.hole(arm, bore_d, on=(left + stem_w / 2, bore_y))
    return arm


def bevel_leg(arm, x, y, t, sn, c):
    plane = s3d.Frame((x, y, -t / 2), normal=(c, -sn, -1))
    return s3d.split(arm, plane, keep="above")
