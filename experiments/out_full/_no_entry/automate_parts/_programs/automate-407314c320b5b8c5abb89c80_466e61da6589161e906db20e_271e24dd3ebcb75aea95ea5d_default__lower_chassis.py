import math

import sand3d as s3d


def lower_chassis_alone():
    b0 = lower_chassis_body()
    return s3d.assembly("lower_chassis_alone", b0)


def lower_chassis_body():
    return s3d.group(
        "lower_chassis_body",
        s3d.transform(lower_chassis("lower_chassis"), x=0, y=0, z=11.86, rx=0, ry=0, rz=0),
    )


def lower_chassis(
    name,
    w=162,
    d=129.9,
    h=23,
    wall=3,
    floor=2,
    boss_d=10,
    bore_d=6,
    post_h=15,
    rib_pitch=36,
    rib_length=22,
):
    outline = s3d.poly(
        [
            (-w / 2, -d / 2 + 10),
            (-w / 2 + 50, -d / 2),
            (w / 2 - 50, -d / 2),
            (w / 2, -d / 2 + 10),
            (w / 2, d / 2 - 7),
            (w / 2 - 36, d / 2),
            (-w / 2 + 36, d / 2),
            (-w / 2, d / 2 - 7),
        ],
        fillet=boss_d,
    )
    tray = s3d.extrude(name, outline, h)
    tray = s3d.shell(tray, wall, open="top")
    tray = s3d.at(tray, y=1.324, z=-h / 2)
    tray = screw_posts(tray, w, boss_d, bore_d, post_h, h)
    ribs = s3d.extrude("mounting_rib", s3d.rect(wall, rib_length), post_h)
    ribs = s3d.at(ribs, on=s3d.grid(2, 1, rib_pitch), y=-10, z=-h / 2 + floor)
    tray = s3d.join(tray, ribs)
    return floor_details(tray, h, wall, rib_length)


def screw_posts(tray, w, diameter, bore, height, h):
    for nx, ny, px, py, y in (
        (2, 3, w - diameter, 47.265, 3.94),
        (2, 1, 101.4, 0, 59.86),
        (2, 1, 77.3, 0, -55.92),
    ):
        frames = s3d.grid(nx, ny, px, py, on=s3d.Frame((0, y, -h / 2 + diameter / 2)))
        post = s3d.extrude("screw_post", s3d.circle(diameter), height)
        tray = s3d.join(tray, s3d.at(post, on=frames))
        holes = s3d.grid(nx, ny, px, py, on=s3d.Frame((0, y, -h / 2 + diameter / 2 + height)))
        tray = s3d.hole(tray, bore, on=holes, depth=height)
    return tray


def floor_details(tray, h, wall, rib_length):
    pad = s3d.extrude("connector_pad", s3d.rect(rib_length + wall * 2, rib_length - wall * 2), wall)
    tray = s3d.join(tray, s3d.at(pad, y=8, z=-h / 2 + wall / 2))
    for x, y, width, depth in ((-10, 8, 8, 8), (0, 11, 7, 5), (4, 4, 3, 3), (0, 61, 50, 6)):
        tray = s3d.pocket(tray, s3d.rect(width, depth), on=s3d.Frame((x, y, h / 2)))
    rail = s3d.extrude("floor_rail", s3d.rect(130, 1), 1)
    tray = s3d.join(tray, s3d.at(rail, y=24, z=-h / 2 + wall))
    feet = s3d.extrude("mount_pad", s3d.circle(5), wall)
    tray = s3d.join(tray, s3d.at(feet, on=s3d.grid(2, 1, 80), y=-28, z=-h / 2 + wall))
    return tray
