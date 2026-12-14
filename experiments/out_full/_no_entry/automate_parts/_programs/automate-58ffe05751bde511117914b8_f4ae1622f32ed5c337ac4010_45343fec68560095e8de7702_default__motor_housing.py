import math

import sand3d as s3d


def motor_housing_alone():
    b0 = motor_housing_body()
    return s3d.assembly("motor_housing_alone", b0)


def motor_housing_body():
    return s3d.group(
        "motor_housing_body",
        s3d.transform(motor_housing("motor_housing"), x=0, y=0, z=12.2, rx=0, ry=0, rz=0),
    )


def motor_housing(
    name,
    w=54.34,
    d=24.34,
    h=24.39,
    wall=1.5,
    shell_h=22.4,
    rear=-21.4,
    front=15.7,
    side_lo=-8.9,
    side_hi=9.6,
    sleeve_l=11.4,
    screw_x=11.2,
    screw_z=9,
    screw_d=3,
):
    body = rounded_case(name, rear, front, shell_h, 5, side_hi - side_lo, (side_lo + side_hi) / 2)
    inside = rounded_case(
        "cavity", rear + wall, front - wall, shell_h - 2 * wall, 5 - wall, 15.7, 0.45
    )
    body = s3d.cut(body, inside)
    boss = s3d.at(
        s3d.extrude("screw_boss", s3d.circle(2 * screw_d), 15.7, both=True),
        rx=90,
        x=screw_x,
        y=0.45,
        z=screw_z,
    )
    clip = s3d.extrude("boss_trim", s3d.rect(w, d), shell_h, both=True)
    boss = s3d.intersect(boss, clip)
    body = s3d.join(body, boss, s3d.transform(s3d.copy(boss), mirror="z"))
    body = s3d.hole(
        body,
        screw_d,
        on=s3d.grid(
            1,
            2,
            0,
            2 * screw_z,
            on=s3d.Frame((screw_x, side_hi, 0), normal=(0, 1, 0), up=(0, 0, 1)),
        ),
    )
    sleeve = s3d.extrude(
        "sleeve",
        flat_round(shell_h, 8.6),
        sleeve_l,
        on=s3d.Frame((front, -0.3, 0), normal=(1, 0, 0), up=(0, 0, 1)),
    )
    sleeve = s3d.pocket(
        sleeve,
        flat_round(20.2, 7.76),
        on=s3d.Frame((front + sleeve_l, -0.3, 0), normal=(1, 0, 0), up=(0, 0, 1)),
        depth=sleeve_l,
    )
    sleeve = s3d.pocket(
        sleeve,
        s3d.rect(3, 7),
        on=s3d.Frame((22.5, 8.3, 0), normal=(0, 1, 0), up=(0, 0, 1)),
        depth=d,
    )
    latch = s3d.at(s3d.extrude("latch", s3d.rect(3, 3), 3, both=True), x=22.5, y=10.3)
    sleeve = s3d.join(sleeve, latch, s3d.transform(s3d.copy(latch), mirror="y", y=-0.6))
    body = s3d.join(body, sleeve)
    tab = s3d.at(
        s3d.extrude("rear_tab", s3d.rect(w / 2 + rear, 5.8), 3.3, both=True),
        rx=90,
        x=(rear - w / 2) / 2,
        y=0.45,
    )
    tab = s3d.hole(tab, 2.9, on=s3d.Frame((-24.25, 3, 0), normal=(0, 1, 0)))
    body = s3d.join(body, tab)
    boss = s3d.at(s3d.extrude("centre_boss", s3d.circle(5), 19, both=True), rx=90, x=-9.8, y=0.6)
    body = s3d.join(body, boss)
    body = s3d.hole(body, 2, on=s3d.Frame((-9.8, side_hi + wall, 0), normal=(0, 1, 0)))
    pin = s3d.at(s3d.extrude("pin", s3d.circle(3.9), 2.1), rx=-90, x=1.8, y=side_hi)
    return s3d.join(body, pin)


def rounded_case(name, left, right, height, radius, depth, y):
    p = s3d.poly(
        [
            (left + radius, -height / 2),
            (right, -height / 2),
            (right, height / 2),
            (left + radius, height / 2),
            s3d.arc(center=(left + radius, height / 2 - radius), r=radius, start=90, end=180),
            (left, -height / 2 + radius),
            s3d.arc(center=(left + radius, -height / 2 + radius), r=radius, start=180, end=270),
        ]
    )
    return s3d.at(s3d.extrude(name, p, depth, both=True), rx=90, y=y)


def flat_round(d, half_width):
    a = math.degrees(math.acos(half_width / (d / 2)))
    return s3d.poly(
        [s3d.arc(r=d / 2, start=a, end=180 - a), s3d.arc(r=d / 2, start=180 + a, end=360 - a)]
    )
