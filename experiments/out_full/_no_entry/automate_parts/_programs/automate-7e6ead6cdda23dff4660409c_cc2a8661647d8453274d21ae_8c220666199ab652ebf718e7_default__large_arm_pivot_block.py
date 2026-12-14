import math

import sand3d as s3d


def large_arm_pivot_block_alone():
    b0 = large_arm_pivot_block_body()
    return s3d.assembly("large_arm_pivot_block_alone", b0)


def large_arm_pivot_block_body():
    return s3d.group(
        "large_arm_pivot_block_body",
        s3d.transform(
            large_arm_pivot_block("large_arm_pivot_block"), x=0, y=0, z=16.05, rx=0, ry=0, rz=0
        ),
    )


def large_arm_pivot_block(name, w=32.09, length=50.01, h=32.09):
    depth = length - 10
    body = s3d.extrude(name, s3d.rect(w, depth), h, both=True)
    cutter = s3d.extrude("relief", s3d.poly([(-5, -h / 2), (5, -h / 2), (0, -5)]), depth, both=True)
    cutter = s3d.at(cutter, rx=90)
    body = s3d.cut(body, cutter)
    boss = s3d.at(s3d.cylinder("boss", 10, 5), y=depth / 2 + 5, rx=90)
    other = s3d.transform(s3d.copy(boss), mirror="y")
    return s3d.join(body, boss, other)
