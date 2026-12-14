import math

import sand3d as s3d


def enclosure_base_alone():
    b0 = enclosure_base_body()
    return s3d.assembly("enclosure_base_alone", b0)


def enclosure_base_body():
    return s3d.group(
        "enclosure_base_body",
        s3d.transform(enclosure_base("enclosure_base"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def enclosure_base(
    name, w=85, d=60, h=25, wall=2, land=10, screw_d=3, boss_d=6, boss_h=5, rib_h=10
):
    base = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    base = s3d.shell(base, wall, open="top")
    base = corner_lands(base, w, d, h, wall, land, screw_d)
    base = partition(base, wall, rib_h, -h / 2 + wall)
    base = mounting_boss(base, boss_d, boss_h, screw_d, -h / 2 + wall, 11.54, -10)
    base = mounting_boss(base, boss_d, boss_h, screw_d, -h / 2 + wall, 28.31, -10)
    return ports(base, w, d, wall)


def corner_lands(base, w, d, h, wall, land, screw_d):
    frames = s3d.grid(2, 2, w - 2 * wall - land, d - 2 * wall - land)
    pad = s3d.extrude("screw_land", s3d.rect(land, land), h - wall)
    base = s3d.join(base, s3d.at(pad, on=frames, z=-h / 2 + wall))
    return s3d.hole(
        base,
        screw_d,
        depth=12,
        on=s3d.grid(2, 2, w - 2 * wall - land, d - 2 * wall - land).move(z=h / 2),
    )


def partition(base, t, height, z):
    upright = s3d.at(s3d.extrude("partition", s3d.rect(t, 37), height), x=-17, y=-9.5, z=z)
    short = s3d.at(s3d.extrude("return", s3d.rect(t, 24), height), x=-26.5, y=-3, z=z)
    bridge = s3d.at(s3d.extrude("bridge", s3d.rect(11.5, t), height), x=-21.75, y=8, z=z)
    return s3d.join(base, upright, short, bridge)


def mounting_boss(base, diameter, height, bore, z, x, y):
    boss = s3d.at(s3d.cylinder("boss", diameter, height), x=x, y=y, z=z)
    boss = s3d.hole(boss, bore, depth=height, on=s3d.Frame((x, y, z + height)))
    return s3d.join(base, boss)


def ports(base, w, d, t):
    base = s3d.hole(base, 5, on=s3d.Frame((w / 2, -13, -3), normal=(1, 0, 0)), depth=t)
    return s3d.pocket(
        base, s3d.rect(5, 7), depth=t, on=s3d.Frame((-22, d / 2, 2), normal=(0, 1, 0))
    )
