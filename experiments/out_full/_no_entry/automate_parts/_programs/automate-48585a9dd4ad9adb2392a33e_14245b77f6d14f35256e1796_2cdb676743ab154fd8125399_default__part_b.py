import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=87.5, rx=0, ry=0, rz=0),
    )


def part_b(name, width=95, depth=10, height=175):
    leg = (width - depth) / 2
    upright = s3d.extrude("upright", s3d.rect(depth, depth), height - depth, both=True)
    left = s3d.at(s3d.copy(upright), x=-width / 2 + depth / 2, z=-depth / 2)
    right = s3d.at(upright, x=width / 2 - depth / 2, z=-depth / 2)
    top = s3d.at(
        s3d.extrude("top", s3d.rect(width, depth), depth, both=True), z=height / 2 - depth / 2
    )
    return s3d.join(left, right, top)
