import math

import sand3d as s3d


def case_tray_alone():
    b0 = case_tray_body()
    return s3d.assembly("case_tray_alone", b0)


def case_tray_body():
    return s3d.group(
        "case_tray_body",
        s3d.transform(case_tray("case_tray"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def case_tray(
    name,
    length=65.92,
    width=27,
    height=20,
    end_r=15,
    corner_r=5,
    floor=2,
    wall=2,
    opening=45,
    slot_width=5,
    boss_d=7,
    bore_d=4,
    boss_x=15,
    boss_y=7.5,
):
    outline = tray_outline(length, width, end_r, corner_r)
    tray = s3d.at(s3d.extrude(name, outline, height), z=-height / 2)
    tray = stepped_cavity(tray, opening, width, height, floor, wall, slot_width, length)
    tray = mounting_bosses(tray, boss_d, bore_d, boss_x, boss_y, height, floor, wall)
    return tray


def tray_outline(length, width, radius, corner):
    cx = length / 2 - radius
    cy = width / 2 - corner
    dx = math.sqrt((radius - corner) ** 2 - cy**2)
    a = math.degrees(math.atan2(cy, dx))
    x = cx + dx
    return s3d.poly(
        [
            (-x, -width / 2),
            (x, -width / 2),
            s3d.arc((x, -cy), corner, 270, 360 - a),
            s3d.arc((cx, 0), radius, -a, a),
            s3d.arc((x, cy), corner, a, 90),
            (-x, width / 2),
            s3d.arc((-x, cy), corner, 90, 180 - a),
            s3d.arc((-cx, 0), radius, 180 - a, 180 + a),
            s3d.arc((-x, -cy), corner, 180 + a, 270),
        ]
    )


def stepped_cavity(tray, opening, width, height, floor, wall, slot_width, length):
    bottom = -height / 2 + floor
    upper = bottom + 2 * wall
    cavity = s3d.at(s3d.box("upper_cavity", opening, width - 2 * wall, height), z=upper)
    lower = s3d.at(s3d.box("lower_cavity", opening - wall, width - 3 * wall, height), z=bottom)
    gap = s3d.at(s3d.box("end_slots", length + wall, slot_width, height), z=bottom)
    return s3d.cut(tray, cavity, lower, gap)


def mounting_bosses(tray, diameter, bore, x, y, height, floor, wall):
    boss = s3d.at(s3d.cylinder("boss", diameter, 2 * wall), x=-x, y=y, z=-height / 2 + floor)
    other = s3d.transform(s3d.copy(boss), rz=180)
    tray = s3d.join(tray, boss, other)
    frames = s3d.ring(2, math.hypot(x, y), start=math.degrees(math.atan2(y, -x)))
    return s3d.hole(tray, bore, on=frames)
