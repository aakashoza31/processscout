import math

import sand3d as s3d


def part_35_08_02_000_outline_alone():
    b0 = part_35_08_02_000_outline_body()
    return s3d.assembly("part_35_08_02_000_outline_alone", b0)


def part_35_08_02_000_outline_body():
    return s3d.group(
        "part_35_08_02_000_outline_body",
        s3d.transform(
            part_35_08_02_000_outline("part_35_08_02_000_outline"),
            x=0,
            y=0,
            z=22.1,
            rx=0,
            ry=0,
            rz=0,
        ),
    )


def part_35_08_02_000_outline(
    name,
    length=80.92,
    shaft_d=41.27,
    lip_d=44.2,
    lip_w=1.14,
    lip_x=34.81,
    end_d=42,
    end_w=3.31,
    end_x=38.56,
    right_bore=28.45,
    counter_d=33.02,
    counter_depth=4.83,
    bore_depth=9.22,
    left_bore=34.92,
    left_depth=10.16,
    boss_d=28.8,
    boss_length=4.89,
):
    core = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), length, both=True), ry=90)
    lip = s3d.at(s3d.extrude("lip", s3d.circle(lip_d), lip_w, both=True), ry=90, x=lip_x)
    end = s3d.at(s3d.extrude("end", s3d.circle(end_d), end_w, both=True), ry=90, x=end_x)
    body = s3d.join(core, lip, end)
    body = end_recesses(
        body, length, right_bore, counter_d, counter_depth, bore_depth, left_bore, left_depth
    )
    boss = s3d.at(
        s3d.extrude("boss", s3d.circle(boss_d), boss_length),
        ry=90,
        x=-length / 2 + left_depth - boss_length,
    )
    return s3d.join(body, boss)


def end_recesses(
    body, length, right_bore, counter_d, counter_depth, bore_depth, left_bore, left_depth
):
    right = s3d.Frame((length / 2, 0, 0), normal=(1, 0, 0))
    left = s3d.Frame((-length / 2, 0, 0), normal=(-1, 0, 0))
    s3d.hole(body, right_bore, on=right, depth=counter_depth + bore_depth)
    s3d.hole(body, counter_d, on=right, depth=counter_depth)
    s3d.hole(body, left_bore, on=left, depth=left_depth)
    return body
