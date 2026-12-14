import math

import sand3d as s3d


def inner_tray_alone():
    b0 = inner_tray_body()
    return s3d.assembly("inner_tray_alone", b0)


def inner_tray_body():
    return s3d.group(
        "inner_tray_body",
        s3d.transform(inner_tray("inner_tray"), x=0, y=0, z=9.5, rx=0, ry=0, rz=0),
    )


def inner_tray(name, w=150.24, d=67.87, h=19, wall=3, floor=2, radius=7.1):
    tray = s3d.extrude(name, s3d.rect(w, d, r=radius), h, both=True)
    cavity = s3d.at(
        s3d.extrude("inside", s3d.rect(w - 2 * wall, d - 2 * wall, r=radius - wall), h),
        z=-h / 2 + floor,
    )
    s3d.cut(tray, cavity)
    lower_rail(tray, w - 2 * radius, wall, d, -h / 2 + floor + wall, h, -1)
    tool = s3d.at(s3d.box("front opening", 56, wall * 3, h), x=-19, y=d / 2, z=-0.5)
    s3d.cut(tray, tool)
    tabs(tray, wall, d, h, floor, 2, -55.5, 55)
    tabs(tray, wall, d, h, floor, 3, -33, 43)
    floor_boss(tray, 48.52, 20.74, 8.3, -h / 2 + floor, wall)
    floor_boss(tray, -57.48, -7.46, 8.3, -h / 2 + floor, wall)
    floor_boss(tray, 54.52, -7.46, 8.3, -h / 2 + floor, wall)
    floor_boss(tray, -56.48, 20.74, 8.76, -h / 2 + floor, wall)
    return tray


def tabs(tray, wall, depth, height, floor, width, left, right):
    tab = s3d.box("tab", width, wall, height - floor - wall)
    frames = s3d.grid(
        2,
        1,
        right - left,
        on=s3d.Frame(((left + right) / 2, -depth / 2 + wall / 2, -height / 2 + floor + wall)),
    )
    s3d.join(tray, s3d.at(tab, on=frames))


def lower_rail(tray, length, wall, depth, level, height, side):
    tool = s3d.at(s3d.box("rail relief", length, wall * 3, height), y=side * depth / 2, z=level)
    s3d.cut(tray, tool)


def floor_boss(tray, x, y, diameter, level, height):
    boss = s3d.at(s3d.cylinder("boss", diameter, height), x=x, y=y, z=level)
    s3d.join(tray, boss)
    s3d.hole(tray, 2.5, on=(x, y))
