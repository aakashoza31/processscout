import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=15.88, rx=0, ry=0, rz=0),
    )


def part_a(name, w=615.95, d=406.4, h=31.75, lip=12.7, left_width=50.8, right_width=38.1):
    t = h / 10
    rail = channel("rail", w, lip, h, t)
    rail = s3d.at(rail, y=d / 2 - lip / 2)
    twin = s3d.transform(s3d.copy(rail), mirror="y")
    left = s3d.extrude("left_crossmember", s3d.rect(left_width, d), 2 * t)
    left = s3d.at(left, x=-w / 2 + left_width / 2, z=-h / 2)
    right = s3d.extrude("right_crossmember", s3d.rect(right_width, d), 2 * t)
    right = s3d.at(right, x=w / 2 - right_width / 2, z=-h / 2)
    upright = s3d.extrude("end_wall", s3d.rect(2 * t, d - 2 * t), h - t)
    upright = s3d.at(upright, x=w / 2 - t, z=-h / 2)
    return s3d.join(rail, twin, left, right, upright)


def channel(name, length, width, height, thickness):
    web = s3d.extrude(name, s3d.rect(length, thickness), height, both=True)
    web = s3d.at(web, y=(width - thickness) / 2)
    flange = s3d.extrude("lip", s3d.rect(length, width), thickness, both=True)
    flange = s3d.at(flange, z=(height - thickness) / 2)
    lower = s3d.transform(s3d.copy(flange), mirror="z")
    return s3d.join(web, flange, lower)
