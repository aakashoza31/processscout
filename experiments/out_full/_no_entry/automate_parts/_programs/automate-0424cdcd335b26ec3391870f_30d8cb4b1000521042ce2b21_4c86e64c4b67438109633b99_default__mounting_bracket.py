import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=37.52, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name,
    w=140,
    t=5,
    h=75,
    web=20,
    arm_pitch=80,
    arm_w=10,
    shoulder=25,
    radius=5,
    rim=2,
    relief=3,
    pin_d=5,
    bore_d=6,
    bore_pitch=25,
    bore_center=-27.5,
):
    plate = s3d.extrude(
        name, bracket_outline(w, web, arm_pitch, arm_w, shoulder, radius), t, both=True
    )
    inner = bracket_outline(
        w - 2 * rim, web - 2 * rim, arm_pitch, arm_w - 2 * rim, shoulder - rim, radius + rim
    )
    s3d.pocket(plate, inner, depth=relief, on=plate.face("top"))
    rib = s3d.extrude("horizontal rib", s3d.rect(w, 2 * rim), t, both=True)
    cross = s3d.extrude("vertical rib", s3d.rect(2 * rim, web), t, both=True)
    s3d.join(plate, rib, cross)
    boss = s3d.extrude("bore bosses", s3d.circle(bore_d + 2 * rim), t, both=True)
    frames = s3d.grid(2, 1, bore_pitch, on=s3d.Frame((bore_center, 0, 0)))
    s3d.join(plate, s3d.at(boss, on=frames))
    s3d.hole(plate, bore_d, on=s3d.grid(2, 1, bore_pitch, on=s3d.Frame((bore_center, 0, t / 2))))
    plate = s3d.at(plate, rx=90)
    pin = s3d.at(s3d.cylinder("pin", pin_d, h / 2 - shoulder), x=arm_pitch / 2, z=shoulder)
    twin = s3d.transform(s3d.copy(pin), mirror="x")
    lower = s3d.transform(s3d.copy(pin), mirror="z")
    lower_twin = s3d.transform(s3d.copy(twin), mirror="z")
    s3d.join(plate, pin, twin, lower, lower_twin)
    return plate


def bracket_outline(w, web, pitch, arm, shoulder, r):
    a = pitch / 2
    b = web / 2
    left = a - arm / 2 - r
    right = a + arm / 2 + r
    return s3d.poly(
        [
            (-w / 2, -b),
            (-right, -b),
            s3d.arc(center=(-right, -b - r), r=r, start=90, end=0),
            (-a - arm / 2, -shoulder),
            (-a + arm / 2, -shoulder),
            (-a + arm / 2, -b - r),
            s3d.arc(center=(-left, -b - r), r=r, start=180, end=90),
            (left, -b),
            s3d.arc(center=(left, -b - r), r=r, start=90, end=0),
            (a - arm / 2, -shoulder),
            (a + arm / 2, -shoulder),
            (a + arm / 2, -b - r),
            s3d.arc(center=(right, -b - r), r=r, start=180, end=90),
            (w / 2, -b),
            (w / 2, b),
            (right, b),
            s3d.arc(center=(right, b + r), r=r, start=270, end=180),
            (a + arm / 2, shoulder),
            (a - arm / 2, shoulder),
            (a - arm / 2, b + r),
            s3d.arc(center=(left, b + r), r=r, start=0, end=-90),
            (-left, b),
            s3d.arc(center=(-left, b + r), r=r, start=270, end=180),
            (-a + arm / 2, shoulder),
            (-a - arm / 2, shoulder),
            (-a - arm / 2, b + r),
            s3d.arc(center=(-right, b + r), r=r, start=0, end=-90),
            (-w / 2, b),
        ]
    )
