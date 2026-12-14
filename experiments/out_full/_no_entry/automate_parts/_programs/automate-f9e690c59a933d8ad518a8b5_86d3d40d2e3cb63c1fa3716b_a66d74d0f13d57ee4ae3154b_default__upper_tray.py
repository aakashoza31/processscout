import math

import sand3d as s3d


def upper_tray_alone():
    b0 = upper_tray_body()
    return s3d.assembly("upper_tray_alone", b0)


def upper_tray_body():
    return s3d.group(
        "upper_tray_body",
        s3d.transform(upper_tray("upper_tray"), x=0, y=0, z=3.85, rx=0, ry=0, rz=0),
    )


def upper_tray(
    name,
    w=33.5,
    length=59.85,
    h=7.7,
    tray_length=48,
    wall=1.5,
    floor=1.9,
    corner=3,
    loop_d=18,
    loop_bore=12.8,
    loop_y=20.18,
    bore_y=20.89,
    rim_radius=1,
    screw_d=2.5,
    screw_inset=14.5,
    relief_d=12,
    relief_inset=7.5,
):
    tray_start = -length / 2
    tray_end = tray_start + tray_length
    tray_y = (tray_start + tray_end) / 2
    tray = s3d.at(s3d.extrude(name, s3d.rect(w, tray_length, r=corner), h, both=True), y=tray_y)
    s3d.pocket(
        tray,
        s3d.rect(w - 2 * wall, tray_length - 2 * wall),
        depth=h - floor,
        on=s3d.Frame((0, tray_y, h / 2)),
    )
    add_loop(tray, loop_d, loop_bore, h, loop_y, bore_y, tray_end, -h / 2, rim_radius)
    add_floor_hole(tray, screw_d, tray_start + screw_inset, -h / 2, rim_radius)
    add_relief(tray, relief_d, w - 2 * wall, tray_start + relief_inset, h / 2)
    return tray


def add_loop(tray, diameter, bore, height, y, inner_y, end, z, radius):
    loop = s3d.at(s3d.cylinder("loop", diameter, height), y=y, z=z)
    s3d.hole(loop, bore, on=(0, inner_y))
    s3d.fillet(loop, radius, edges="top bottom")
    loop = s3d.split(loop, s3d.Frame((0, end, 0), normal=(0, 1, 0)), keep="above")
    s3d.join(tray, loop)


def add_floor_hole(tray, diameter, y, z, chamfer):
    s3d.hole(
        tray, diameter, on=s3d.Frame((0, y, z), normal=(0, 0, -1)), csk=(diameter + 2 * chamfer, 90)
    )


def add_relief(tray, diameter, length, y, z):
    s3d.hole(tray, diameter, on=s3d.Frame((-length / 2, y, z), normal=(-1, 0, 0)), depth=length)
