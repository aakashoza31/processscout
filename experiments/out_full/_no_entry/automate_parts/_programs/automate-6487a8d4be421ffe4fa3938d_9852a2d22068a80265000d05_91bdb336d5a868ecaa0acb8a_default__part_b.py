import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=6.54, rx=0, ry=0, rz=0),
    )


def part_b(
    name,
    width=9.5,
    length=29,
    bottom=-3.83,
    tail_top=3.38,
    pivot_y=10.24,
    pivot_z=1.84,
    cradle_d=8,
    cradle_length=10.19,
    bore_d=3.6,
    web_width=6,
    passage_d=3,
    collar_d=5,
    collar_length=1,
):
    r = width / 2
    end_y = length / 2 - 0.01
    tail_y = -end_y + r
    side = s3d.poly(
        [
            (-end_y, bottom),
            (end_y, bottom),
            (end_y, pivot_z),
            s3d.arc(center=(pivot_y, pivot_z), r=end_y - pivot_y, start=0, end=140),
            (5, 3.4),
            (2.65, 3.19),
            (1.5, 0.9),
            (-2, 0.9),
            (tail_y, tail_top),
            (-end_y, tail_top),
        ]
    )
    ob = s3d.at(s3d.extrude(name, side, width, both=True), rx=90, rz=90)
    plan = s3d.poly(
        [
            (-r, end_y),
            (-r, tail_y),
            s3d.arc(center=(0, tail_y), r=r, start=180, end=360),
            (r, end_y),
        ]
    )
    envelope = s3d.at(s3d.extrude("tail_outline", plan, length), z=bottom)
    ob = s3d.intersect(ob, envelope)
    ob = inclined_cradle(ob, cradle_d, cradle_length)
    ob = hinge_web(ob, web_width, pivot_y, pivot_z, end_y)
    collar = s3d.at(
        s3d.extrude("collar", s3d.circle(collar_d), collar_length, both=True), rx=60, y=0.5, z=0.97
    )
    ob = s3d.join(ob, collar)
    ob = s3d.hole(ob, passage_d, on=s3d.Frame((0, -3.48, 3.27), normal=(0, -math.sqrt(3) / 2, 0.5)))
    ob = s3d.hole(ob, bore_d, on=s3d.Frame((0, tail_y, tail_top)))
    ob = s3d.hole(ob, passage_d, on=s3d.Frame((r, pivot_y, pivot_z), normal=(1, 0, 0)))
    return ob


def inclined_cradle(ob, diameter, length):
    tool = s3d.at(
        s3d.extrude("cradle", s3d.circle(diameter), length, both=True), rx=60, y=-3.48, z=3.27
    )
    return s3d.cut(ob, tool)


def hinge_web(ob, width, y, z, end_y):
    radius = 2.5
    outline = s3d.poly(
        [
            (2.65, 3.19),
            (6.76, 4.1),
            (y, z + radius),
            s3d.arc(center=(y, z), r=radius, start=90, end=25),
            (end_y, -1.8),
            (end_y + 1, -1.8),
            (end_y + 1, z + radius * 2),
            (2.65, z + radius * 2),
        ]
    )
    tool = s3d.at(s3d.extrude("web_relief", outline, width, both=True), rx=90, rz=90)
    return s3d.cut(ob, tool)
