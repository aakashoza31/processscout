import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=12.47, rx=0, ry=0, rz=0),
    )


def part_a(
    name,
    w=64.3,
    d=50.8,
    h=24.94,
    outer_d=46.35,
    inner_d=38.1,
    boss_d=15.88,
    boss_length=19.05,
    pin_d=3.17,
    flange_d=10.16,
    blend_d=8.07,
    screw_d=9.53,
    counter_d=14.66,
):
    cx, cz = -1.1, -10.71
    bx, bz = 21.92, 3.8
    bottom = -3.41
    arch = s3d.at(s3d.extrude(name, s3d.circle(outer_d), d, both=True), x=cx, z=cz, rx=90)
    s3d.hole(arch, inner_d, on=s3d.Frame((cx, 0, -16.11), (0, 1, 0)))
    s3d.intersect(arch, s3d.at(s3d.box("clip", w, d, h), z=bottom))
    boss = s3d.at(
        s3d.extrude("boss", s3d.circle(boss_d), boss_length, both=True), x=-24.21, z=-4.53, rx=90
    )
    flange = s3d.at(
        s3d.extrude("flange", s3d.circle(flange_d), d, both=True), x=27.44, z=-5.31, rx=90
    )
    s3d.intersect(flange, s3d.at(s3d.box("clip", w, d, h), z=bottom))
    distance = math.hypot(bx - cx, bz - cz)
    tx = cx + (bx - cx) * outer_d / 2 / distance
    tz = cz + (bz - cz) * outer_d / 2 / distance
    web = s3d.extrude(
        "web",
        s3d.poly(
            [
                (tx, tz),
                (bx, bz),
                (bx, bz - blend_d / 2),
                (27.44, bz - blend_d / 2),
                (27.44, bottom),
                (tx, bottom),
            ]
        ),
        d,
        both=True,
    )
    s3d.at(web, rx=90)
    s3d.join(arch, boss, flange, web)
    side_reliefs(arch, boss_d, x=-24.21, z=-4.53, width=d, length=(d - boss_length) / 2)
    side_reliefs(arch, blend_d, x=bx, z=bz, width=d, length=19.33)
    s3d.hole(arch, pin_d, on=s3d.Frame((-24.21, 0, -4.53), (0, 1, 0)))
    s3d.hole(arch, screw_d, on=s3d.Frame((22.63, 0, 5.67)), depth=9.08, cbore=(counter_d, 5.9))
    return arch


def side_reliefs(ob, diameter, *, x, z, width, length):
    frames = s3d.grid(1, 2, py=width - length)
    frames = [f.move(x=x, y=-length / 2, z=z).turn(rx=90) for f in frames]
    s3d.hole(ob, diameter, on=frames, depth=length)
