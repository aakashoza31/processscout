import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=100, rx=0, ry=0, rz=0),
    )


def part_b(name, width=200, depth=15.75, height=200):
    member = height - 180
    rail = s3d.extrude(name, s3d.rect(width, depth), member)
    rail = s3d.at(rail, z=height - member)
    leg = s3d.extrude("leg", s3d.rect(member, depth), height - member)
    left = s3d.at(s3d.copy(leg), x=-(width - member) / 2)
    right = s3d.at(leg, x=(width - member) / 2)
    s3d.join(rail, left, right)
    return s3d.transform(rail, z=-height / 2)
