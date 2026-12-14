import math

import sand3d as s3d


def linear_bearing_carriage_alone():
    b0 = linear_bearing_carriage_body()
    return s3d.assembly("linear_bearing_carriage_alone", b0)


def linear_bearing_carriage_body():
    return s3d.group(
        "linear_bearing_carriage_body",
        s3d.transform(
            linear_bearing_carriage("linear_bearing_carriage"), x=0, y=0, z=13.05, rx=0, ry=0, rz=0
        ),
    )


def linear_bearing_carriage(
    name, width=76.07, depth=35.07, height=26.1, run=25, corner=5, bore=8.3
):
    x0 = -width / 2
    y0 = depth / 2 - 1.075 - run
    # Measured X/Z boundary of the constant-section clamp and mounting tongue.
    side_profile = s3d.poly(
        [
            (x0, 8.05),
            (-18.04, 8.05),
            (-18.04, -3.05),
            s3d.arc(center=(-13.04, -3.05), r=corner, start=180, end=270),
            (-8.96, -8.05),
            s3d.arc(center=(-3.04, -7.05), r=6, start=189.59, end=318.19),
            (31.46, -11.05),
            (31.46, 4.05),
            (8.46, 4.05),
            s3d.arc(center=(1.46, 4.05), r=7, start=0, end=56.3),
            (5.34, 12.05),
            (-11.04, 12.05),
            (-11.04, 11.05),
            (-14.04, 11.05),
            s3d.arc(center=(-14.04, 16.05), r=corner, start=270, end=216.87),
            (x0, 13.05),
        ]
    )
    core = s3d.at(s3d.extrude("core", side_profile, run, both=True), rx=90, y=y0 + run / 2)
    # Plan outline: two nine-millimetre corner rounds on the mounting tongue.
    plan = s3d.poly(
        [
            (x0 + 9, y0),
            (31.46, y0),
            (31.46, y0 + run),
            (x0 + 9, y0 + run),
            s3d.arc(center=(x0 + 9, y0 + run - 9), r=9, start=90, end=180),
            (x0, y0 + 9),
            s3d.arc(center=(x0 + 9, y0 + 9), r=9, start=180, end=270),
        ]
    )
    core = s3d.intersect(core, s3d.extrude("plan", plan, height, both=True))
    boss = s3d.at(s3d.cone("boss", 18, 2.5, d2=10), x=24.46, y=3.96, z=4.05)
    boss = s3d.intersect(boss, s3d.extrude("limit", s3d.rect(62.92, depth), height, both=True))
    ob = s3d.join(
        core,
        boss,
        carriage_foot("right_foot", 10, 26.46, y0),
        carriage_foot("left_foot", 6, 3.96, y0),
    )
    ob.name = name
    slit = s3d.at(
        s3d.extrude("split", s3d.rect(36, run), 1, both=True), x=16, y=y0 + run / 2, z=-6.42
    )
    ob = s3d.cut(ob, slit)
    s3d.hole(ob, bore, on=s3d.Frame(origin=(-3.04, y0, -7.05), normal=(0, -1, 0)))
    s3d.hole(ob, 4.35, on=s3d.Frame(origin=(14.14, y0, -2.55), normal=(0, -1, 0)))
    s3d.hole(ob, 4.5, on=(-28.04, 3.96))
    s3d.hole(ob, 8.35, on=(24.46, 3.96))
    return ob


def carriage_foot(name, width, x, y):
    inner = s3d.at(s3d.extrude(name, s3d.rect(width, 5), 7, both=True), x=x, y=y - 2.5, z=-2.45)
    outer = s3d.at(s3d.extrude("toe", s3d.rect(width, 4), 4, both=True), x=x, y=y - 7, z=-2.55)
    return s3d.join(inner, outer)
