import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=500, rx=0, ry=0, rz=0),
    )


def part_a(name, width=50, depth=25, length=1000):
    wall = 3
    profile = s3d.poly(
        [
            (-width / 2, -depth / 2),
            (width / 2, -depth / 2),
            (width / 2, depth / 2),
            (width / 2 - wall, depth / 2),
            (width / 2 - wall, -depth / 2 + wall),
            (-width / 2 + wall, -depth / 2 + wall),
            (-width / 2 + wall, depth / 2),
            (-width / 2, depth / 2),
        ]
    )
    return s3d.extrude(name, profile, length, both=True)
