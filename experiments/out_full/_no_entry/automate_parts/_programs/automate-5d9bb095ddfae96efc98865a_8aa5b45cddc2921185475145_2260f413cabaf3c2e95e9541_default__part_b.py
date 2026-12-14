import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def part_b(
    name,
    thickness=8,
    pitch_r=29,
    lobe_d=22,
    waist_d=70,
    waist_r=53,
    bore_d=32,
    hex_d=19.6,
    center_y=-7.25,
):
    blank = s3d.extrude(
        name, s3d.offset(s3d.polygon(3, 2 * pitch_r), lobe_d / 2), thickness, both=True
    )
    blank = s3d.at(blank, rz=90, y=center_y)
    origin = s3d.Frame((0, center_y, 0))
    waist = s3d.ring(3, waist_r, start=30, on=origin)
    s3d.hole(blank, waist_d, on=waist)
    center_bore(blank, bore_d, origin)
    hex_holes(blank, hex_d, pitch_r, thickness, origin)
    return blank


def center_bore(ob, d, origin):
    s3d.hole(ob, d, on=origin)


def hex_holes(ob, d, radius, thickness, origin):
    tool = s3d.extrude("hexagon", s3d.polygon(6, d), thickness * 2, both=True)
    s3d.cut(ob, s3d.at(tool, on=s3d.ring(3, radius, start=90, on=origin)))
