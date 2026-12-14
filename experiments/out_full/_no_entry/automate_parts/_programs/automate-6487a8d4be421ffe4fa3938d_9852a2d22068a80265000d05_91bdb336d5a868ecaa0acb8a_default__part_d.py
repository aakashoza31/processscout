import math

import sand3d as s3d


def part_d_alone():
    b0 = part_d_body()
    return s3d.assembly("part_d_alone", b0)


def part_d_body():
    return s3d.group(
        "part_d_body",
        s3d.transform(part_d("part_d"), x=0, y=0, z=6.5, rx=0, ry=0, rz=0),
    )


def part_d(
    name,
    length=69.5,
    width=22.97,
    height=9.93,
    pad=9.5,
    pitch=60,
    floor=-3.86,
    ramp_top=3.35,
    radius=0.5,
):
    rail_length = length - 2 * pad
    rail = section_prism(
        name,
        [
            (-6.7, -1.06),
            (-6.7, ramp_top),
            (5.56, floor + 1),
            (5.56, floor),
            (-5.56, floor),
            (-5.56, -1.06),
        ],
        rail_length,
    )
    rail = s3d.fillet(rail, radius)
    end = s3d.at(end_pad(pad, floor, radius), x=pitch / 2)
    twin = s3d.transform(s3d.copy(end), mirror="x")
    s3d.join(rail, end, twin)
    eye = s3d.extrude("eye", s3d.circle(9), ramp_top - floor)
    eye = s3d.fillet(eye, radius)
    eye = s3d.at(eye, y=-7.02, z=floor)
    s3d.join(rail, eye)
    s3d.hole(rail, 3.6, on=(0, -7.02))
    s3d.hole(rail, 5.66, depth=2.8, on=s3d.Frame((0, -7.02, floor), normal=(0, 0, -1)))
    return rail


def section_prism(name, outline, length):
    return s3d.at(s3d.extrude(name, s3d.poly(outline), length, both=True), rx=90, rz=90)


def end_pad(thickness, floor, radius):
    outline = [
        (-6.7, floor),
        (11.47, floor),
        (11.47, 1.81),
        s3d.arc(center=(7.22, 1.81), r=4.25, start=0, end=140),
        (3.75, 4.22),
        (-0.28, 3.16),
        (-2.52, 3.35),
        (-6.7, -1.06),
    ]
    ob = section_prism("end", outline, thickness)
    plan = s3d.poly(
        [
            (-thickness / 2, 11.47),
            (thickness / 2, 11.47),
            (thickness / 2, -2.7),
            s3d.arc(center=(0.75, -2.7), r=4, start=0, end=-90),
            (-0.75, -6.7),
            s3d.arc(center=(-0.75, -2.7), r=4, start=270, end=180),
        ]
    )
    limit = s3d.at(s3d.extrude("rounded footprint", plan, 20), z=floor)
    ob = s3d.intersect(ob, limit)
    relief = section_prism(
        "saddle",
        [
            (3.75, 4.22),
            (3.75, 8),
            (12, 8),
            (12, 1.81),
            (9.72, 1.81),
            s3d.arc(center=(7.22, 1.81), r=2.5, start=0, end=140),
        ],
        thickness - 1.5,
    )
    ob = s3d.cut(ob, relief)
    ob = s3d.fillet(ob, radius)
    s3d.hole(ob, 3, on=s3d.Frame((0, 7.22, 1.81), normal=(1, 0, 0)))
    bore_frame = s3d.Frame((0, -4.23, 1.93), normal=(0, -0.866, 0.5))
    s3d.hole(ob, 3, on=bore_frame, cbore=(8, 3.96))
    boss = s3d.extrude("boss", s3d.circle(5), 1)
    s3d.hole(boss, 3)
    boss = s3d.at(boss, on=bore_frame.offset(-3.96))
    return s3d.join(ob, boss)
