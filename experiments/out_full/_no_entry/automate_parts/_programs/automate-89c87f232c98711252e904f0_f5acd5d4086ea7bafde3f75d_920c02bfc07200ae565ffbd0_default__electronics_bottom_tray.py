import math

import sand3d as s3d


def electronics_bottom_tray_alone():
    b0 = electronics_bottom_tray_body()
    return s3d.assembly("electronics_bottom_tray_alone", b0)


def electronics_bottom_tray_body():
    return s3d.group(
        "electronics_bottom_tray_body",
        s3d.transform(
            electronics_bottom_tray("electronics_bottom_tray"), x=0, y=0, z=5.15, rx=0, ry=0, rz=0
        ),
    )


def electronics_bottom_tray(
    name,
    w=83.5,
    d=96.25,
    h=10.3,
    wall=2,
    floor=2,
    lug_d=8.5,
    bore=2.8,
    boss_d=5.8,
    boss_h=3.5,
    ear_h=3.5,
    vent_w=26,
    vent_d=5,
    pitch=9.25,
):
    half_w = 31
    ymin = -d / 2
    ymax = 42.47
    bottom = -h / 2
    tray = s3d.at(
        s3d.extrude(name, s3d.rect(2 * half_w, ymax - ymin, r=wall), h),
        y=(ymax + ymin) / 2,
        z=bottom,
    )
    s3d.pocket(
        tray,
        s3d.rect(2 * (half_w - wall), ymax - ymin - 2 * wall),
        depth=h - floor,
        on=s3d.Frame((0, (ymax + ymin) / 2, h / 2)),
    )
    add_ears(tray, 37.5, 39.67, half_w, lug_d, ear_h, bottom, 4.5)
    add_ears(tray, 37.5, -35.33, half_w, lug_d, ear_h, bottom, 4.5)
    add_corners(tray, 25, 44.22, 7.8, h, bottom, bore)
    add_corners(tray, 33, -42.45, 7.8, h, bottom, bore)
    boss = s3d.extrude("board_boss", s3d.circle(boss_d), boss_h + floor)
    s3d.join(tray, s3d.at(boss, on=s3d.grid(2, 2, 49, 58).move(y=6.62, z=bottom)))
    s3d.hole(
        tray,
        bore,
        depth=5,
        on=s3d.grid(2, 2, 49, 58, on=s3d.Frame((0, 6.62, bottom), normal=(0, 0, -1))),
    )
    vents = s3d.extrude("vents", s3d.ellipse(vent_w, vent_d), h * 2, both=True)
    s3d.cut(tray, s3d.at(vents, on=s3d.grid(1, 8, 0, pitch).move(y=-4.125)))
    trim_rim(tray, half_w - wall / 2, -2, 78, wall / 2, h / 2 - wall, h)
    trim_rim(tray, -half_w + wall / 2, -28, 12, wall * 2, 0, h)
    trim_rim(tray, -half_w + wall / 2, -6, 21, wall * 2, 0, h)
    trim_rim(tray, -half_w + wall / 2, 27, 12, wall * 2, wall, h)
    notch = s3d.extrude("end_notch", s3d.rect(14, wall * 2), h * 2, both=True)
    s3d.cut(tray, s3d.at(notch, y=ymax, z=floor))
    return tray


def trim_rim(tray, x, y, length, width, z, height):
    tool = s3d.extrude("rim_relief", s3d.rect(width, length), height)
    s3d.cut(tray, s3d.at(tool, x=x, y=y, z=z))


def add_ears(tray, x, y, half_w, diameter, height, z, hole_d):
    tab = s3d.extrude("ear", s3d.circle(diameter), height)
    web = s3d.at(
        s3d.extrude(
            "ear_web",
            s3d.poly(
                [
                    (-1, -diameter),
                    (x - half_w, -diameter / 2),
                    (x - half_w, diameter / 2),
                    (-1, diameter),
                ],
                fillet=2,
            ),
            height,
        ),
        x=-(x - half_w),
    )
    s3d.join(tab, web)
    s3d.hole(tab, hole_d, on=tab.face("top"))
    tab = s3d.at(tab, x=x, y=y, z=z)
    twin = s3d.transform(s3d.copy(tab), mirror="x")
    s3d.join(tray, tab, twin)


def add_corners(tray, x, y, diameter, height, z, hole_d):
    pad = s3d.extrude("corner", s3d.circle(diameter), height)
    s3d.hole(pad, hole_d, on=pad.face("top"), depth=height - 2)
    pad = s3d.at(pad, x=x, y=y, z=z)
    twin = s3d.transform(s3d.copy(pad), mirror="x")
    s3d.join(tray, pad, twin)
