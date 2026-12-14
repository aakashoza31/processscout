import math

import sand3d as s3d


def hook_arm_alone():
    b0 = hook_arm_body()
    return s3d.assembly("hook_arm_alone", b0)


def hook_arm_body():
    return s3d.group(
        "hook_arm_body",
        s3d.transform(hook_arm("hook_arm"), x=0, y=0, z=62.5, rx=0, ry=0, rz=0),
    )


def hook_arm(name, w=425, t=2, h=125, end_d=50, web=6, slot_d=6, pin_d=10, pilot_d=4):
    r = h - end_d / 2
    cx = -w / 2 + r
    cz = -h / 2 + end_d / 2
    right = w / 2 - end_d / 2
    outline = s3d.poly(
        [
            (cx, cz + r),
            (right, cz + r),
            s3d.arc(center=(right, cz + r - end_d / 2), r=end_d / 2, start=90, end=-90),
            (cx + web, cz + r - end_d),
            (cx + web / 2, cz),
            (cx - end_d, cz),
            s3d.arc(center=(cx - r + end_d / 2, cz), r=end_d / 2, start=0, end=-180),
            s3d.arc(center=(cx, cz), r=r, start=180, end=90),
        ]
    )
    arm = s3d.extrude(name, outline, t, both=True)
    arm = open_web(arm, cx, cz, end_d, web)
    arm = relief_slots(arm, cx, cz, right, r, end_d, slot_d)
    pin = s3d.at(s3d.extrude("pin", s3d.circle(pin_d), t, both=True), x=cx, y=cz)
    s3d.join(arm, pin)
    s3d.hole(arm, pilot_d, on=(cx, cz))
    s3d.hole(arm, pilot_d, on=(cx, cz + r - end_d / 2 + web))
    s3d.hole(arm, pilot_d, on=(cx - r + end_d / 2 - web, cz))
    return s3d.at(arm, rx=90)


def open_web(arm, cx, cz, radius, web):
    angle = math.degrees(math.asin(web / radius))
    profile = s3d.poly(
        [
            (cx - web, cz + web),
            s3d.arc(center=(cx, cz), r=radius, start=180 - angle, end=90 + angle),
        ]
    )
    return s3d.pocket(arm, profile)


def relief_slots(arm, cx, cz, right, r, end_d, width):
    path = s3d.arc(center=(cx, cz), r=r - end_d / 2 - width / 2, start=90, end=180)
    s3d.pocket(arm, s3d.stroke(path, width))
    length = right - cx - end_d / 2 + width
    profile = s3d.slot(length, width)
    return s3d.pocket(
        arm,
        profile,
        on=s3d.Frame(((right + cx + end_d / 2) / 2, cz + r - end_d / 2 - width / 2, 0)),
    )
