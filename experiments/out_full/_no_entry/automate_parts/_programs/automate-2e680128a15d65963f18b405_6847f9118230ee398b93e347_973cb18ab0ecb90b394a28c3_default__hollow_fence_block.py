import math

import sand3d as s3d


def hollow_fence_block_alone():
    b0 = hollow_fence_block_body()
    return s3d.assembly("hollow_fence_block_alone", b0)


def hollow_fence_block_body():
    return s3d.group(
        "hollow_fence_block_body",
        s3d.transform(hollow_fence_block("hollow_fence_block"), x=0, y=0, z=110, rx=0, ry=0, rz=0),
    )


def hollow_fence_block(name, length=499.61, depth=200.48, height=200):
    end_wall = 40
    side_wall = 30
    outer = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    opening = s3d.extrude(
        "opening", s3d.rect(length - 2 * end_wall, depth - 2 * side_wall), height + 2, both=True
    )
    return s3d.cut(outer, opening)
