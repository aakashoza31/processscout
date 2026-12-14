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


def part_a(name):
    width = 1500
    depth = 25.4
    height = 2000
    leg_inner = 598.07
    top_inner = 848.07
    outline = s3d.poly(
        [
            (-width / 2, -height / 2),
            (-leg_inner, -height / 2),
            (-leg_inner, top_inner),
            (leg_inner, top_inner),
            (leg_inner, -height / 2),
            (width / 2, -height / 2),
            (width / 2, height / 2),
            (-width / 2, height / 2),
        ]
    )
    blank = s3d.extrude(name, outline, depth, both=True)
    return s3d.transform(blank, rx=90)
