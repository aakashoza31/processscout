import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=1000, rx=0, ry=0, rz=0),
    )


def part_a(name, width=1500, depth=25, height=2000, rail=100):
    top = s3d.at(s3d.extrude(name, s3d.rect(width, depth), rail, both=True), z=(height - rail) / 2)
    leg = s3d.extrude("leg", s3d.rect(rail, depth), height - rail, both=True)
    left = s3d.at(s3d.copy(leg), x=-(width - rail) / 2, z=-(rail / 2))
    right = s3d.at(leg, x=(width - rail) / 2, z=-(rail / 2))
    s3d.join(top, left, right)
    return top
