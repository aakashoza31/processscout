import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=200, rx=0, ry=0, rz=0),
    )


def part_b(name, w=545, depth=205, h=400, wall=5):
    outer = s3d.extrude(name, s3d.rect(w, h), depth, both=True)
    outer = s3d.at(outer, rx=90)
    inner = s3d.extrude("inner", s3d.rect(w - 2 * wall, h - 2 * wall), depth + 2, both=True)
    inner = s3d.at(inner, rx=90)
    return s3d.cut(outer, inner)
