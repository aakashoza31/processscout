import math
import sand3d as s3d


def electronics_enclosure():
    base = base_body()
    cover = sliding_cover_(base, "cover", x=35.53, y=-23.03, z=25.04)
    return s3d.assembly("electronics_enclosure", base, cover, cover=cover)


def sliding_cover_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cover = s3d.at(cover_body(name), on=frame)
    s3d.joint("cover_slide", cover, frame, kind="prismatic", range=(-44, 0))
    return cover


def base_body():
    enclosure_base_piece = enclosure_base("enclosure_base_piece")
    enclosure_base_piece = s3d.transform(enclosure_base_piece, x=0.03, y=-0.03, z=12.54, rx=0, ry=0, rz=0)
    return s3d.group("base", enclosure_base_piece)


def cover_body(name):
    sliding_cover_piece = sliding_cover(f"{name}_piece")
    sliding_cover_piece = s3d.transform(sliding_cover_piece, x=-35.5, y=23, z=19.95, rx=0, ry=0, rz=0)
    return s3d.group(name, sliding_cover_piece)


def sliding_cover(name, w=85, d=60, t=2):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, 3.2, on=s3d.grid(2, 2, w - 10, d - 10))
    s3d.hole(plate, 10, on=(12, -5))
    return plate


def enclosure_base(name, w=85, d=60, h=25, wall=2, land=10, screw_d=3, boss_d=6, boss_h=5, rib_h=10):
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
    return s3d.pocket(base, s3d.rect(5, 7), depth=t, on=s3d.Frame((-22, d / 2, 2), normal=(0, 1, 0)))
