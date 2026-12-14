import math

import sand3d as s3d


def part_29_69_13_000_outline_alone():
    b0 = part_29_69_13_000_outline_body()
    return s3d.assembly("part_29_69_13_000_outline_alone", b0)


def part_29_69_13_000_outline_body():
    return s3d.group(
        "part_29_69_13_000_outline_body",
        s3d.transform(
            part_29_69_13_000_outline("part_29_69_13_000_outline"),
            x=0,
            y=0,
            z=20.95,
            rx=0,
            ry=0,
            rz=0,
        ),
    )


def part_29_69_13_000_outline(
    name,
    w=40.64,
    d=38.61,
    h=41.91,
    body_d=30.88,
    flange_t=3.17,
    boss_d=25.4,
    boss_h=4.06,
    bore_d=20.52,
    socket_depth=5.21,
    lip=1.02,
):
    base_z = -h / 2 + boss_h + flange_t
    back = -w / 2 + 2.64
    slope_end = w / 2 - 10.16
    core = s3d.extrude(
        name,
        s3d.poly(
            [
                (back, base_z),
                (back, h / 2 - (slope_end - back)),
                (slope_end, h / 2),
                (w / 2, h / 2),
                (w / 2, base_z),
            ]
        ),
        body_d,
        both=True,
    )
    core = s3d.at(core, rx=90)
    flange = s3d.at(s3d.cylinder("flange", d, flange_t), x=-lip, z=base_z - flange_t)
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), x=-lip, z=-h / 2)
    core = s3d.join(core, flange, boss)
    core = front_socket(core, w / 2, 4.32, bore_d, boss_d, socket_depth, lip)
    core = s3d.hole(core, bore_d, on=s3d.Frame((-lip, 0, -h / 2), normal=(0, 0, -1)), depth=lip)
    return core


def front_socket(ob, x, z, bore, outer, depth, lip):
    return s3d.hole(
        ob, bore, on=s3d.Frame((x, 0, z), normal=(1, 0, 0)), depth=depth + lip, cbore=(outer, depth)
    )
