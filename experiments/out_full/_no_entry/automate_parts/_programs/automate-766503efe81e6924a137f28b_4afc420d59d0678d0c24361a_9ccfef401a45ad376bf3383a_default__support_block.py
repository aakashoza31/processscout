import math

import sand3d as s3d


def support_block_alone():
    b0 = support_block_body()
    return s3d.assembly("support_block_alone", b0)


def support_block_body():
    return s3d.group(
        "support_block_body",
        s3d.transform(support_block("support_block"), x=0, y=0, z=438.15, rx=0, ry=0, rz=0),
    )


def support_block(
    name, width=457.2, depth=609.6, height=876.3, wall=50.8, foot=127, upper_opening=165.1
):
    block = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    lower_opening = height - foot - upper_opening - 2 * wall
    front = s3d.bbox(block, "-Y")
    block = front_recess(
        block, front, width - 2 * wall, lower_opening, -height / 2 + foot + lower_opening / 2, wall
    )
    block = front_recess(
        block, front, width - 2 * wall, upper_opening, height / 2 - wall - upper_opening / 2, wall
    )
    return block


def front_recess(block, front, width, height, elevation, depth):
    return s3d.pocket(block, s3d.rect(width, height), depth=depth, on=front.move(y=elevation))
