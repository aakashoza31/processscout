import math

import sand3d as s3d


def lower_tray_alone():
    b0 = lower_tray_body()
    return s3d.assembly("lower_tray_alone", b0)


def lower_tray_body():
    return s3d.group(
        "lower_tray_body",
        s3d.transform(lower_tray("lower_tray"), x=0, y=0, z=3.7, rx=0, ry=0, rz=0),
    )


def lower_tray(
    name, w=33.5, d=48, h=7.4, wall=1.5, floor=1.2, pitch=10.5, hole_d=7.6, boss_d=3.5, rim=0.4
):
    tray = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=wall * 2), h - rim), z=-h / 2)
    tray = tray_cavity(tray, w, d, h, wall, floor)
    lip = s3d.at(s3d.extrude("rim", s3d.rect(w, d, r=wall * 2), rim), z=h / 2 - rim)
    lip = s3d.pocket(lip, s3d.rect(w - 1, d - 1, r=wall * 2 - 0.5))
    tray = s3d.join(tray, lip)
    tray = drain_pattern(tray, hole_d, pitch, 7.51, 3, h)
    boss = s3d.at(s3d.cylinder("boss", boss_d, 4.65), y=-9.5, z=-h / 2 + floor)
    tray = s3d.join(tray, boss)
    tray = s3d.hole(tray, 2.5, on=(0, -9.5))
    pins = s3d.at(
        s3d.cylinder("pin", wall, 4),
        on=s3d.grid(1, 2, py=pitch).move(x=7.51, y=3),
        z=-h / 2 + floor,
    )
    tray = s3d.join(tray, pins)
    tray = s3d.hole(tray, 3, on=s3d.Frame((0, 20, -h / 2), (0, 0, -1)), csk=(5, 90))
    return tray


def tray_cavity(ob, w, d, h, wall, floor):
    a = w / 2 - wall
    b = a - 0.5
    end = d / 2 - wall
    step = -8
    outline = s3d.poly(
        [(-a, -end), (a, -end), (a, step), (b, step), (b, end), (-b, end), (-b, step), (-a, step)]
    )
    tool = s3d.at(s3d.extrude("cavity", outline, h), z=-h / 2 + floor)
    return s3d.cut(ob, tool)


def drain_pattern(ob, diameter, pitch, x, y, height):
    base = s3d.Frame((x, y, -height / 2), (0, 0, -1))
    return s3d.hole(ob, diameter, on=s3d.grid(1, 3, py=pitch, on=base), csk=(10, 90))
