import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=34.92, rx=0, ry=0, rz=0),
    )


def part_a(
    name,
    w=44.45,
    d=58.74,
    h=44.45,
    bore_d=34.92,
    boss_d=19.05,
    hole_d=9.53,
    boss_l=12.7,
    bore_z=0.39,
    left_wall=1.78,
    left_floor=3.365,
    right_wall=1.59,
):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    cross_bore(body, bore_d, d, bore_z)
    upper = s3d.at(s3d.extrude("upper_boss", s3d.circle(boss_d), boss_l), z=h / 2)
    lower = s3d.at(s3d.extrude("lower_boss", s3d.circle(boss_d), boss_l), z=-h / 2 - boss_l)
    s3d.join(body, upper, lower)
    s3d.hole(body, hole_d, on=s3d.Frame((0, 0, h / 2)), depth=boss_l)
    s3d.hole(body, hole_d, on=s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1)), depth=boss_l)
    triangular_relief(body, d, -w / 2 + left_wall, -h / 2 + left_floor, -w / 10, boss_l)
    triangular_relief(body, d, w / 2 - right_wall, -h / 2 + right_wall, w / 10, boss_l)
    return body


def cross_bore(body, diameter, length, height):
    return s3d.hole(
        body, diameter, on=s3d.Frame((0, length / 2, height), normal=(0, -1, 0)), depth=length
    )


def triangular_relief(body, length, outer_x, floor_z, inner_x, height):
    profile = s3d.poly([(outer_x, floor_z), (inner_x, floor_z), (outer_x, floor_z + height)])
    tool = s3d.extrude("triangular_relief", profile, length, both=True)
    return s3d.cut(body, s3d.at(tool, rx=90))
