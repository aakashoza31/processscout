import math

import sand3d as s3d


def guide_block_alone():
    b0 = guide_block_body()
    return s3d.assembly("guide_block_alone", b0)


def guide_block_body():
    return s3d.group(
        "guide_block_body",
        s3d.transform(guide_block("guide_block"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def guide_block(name, length=150, depth=50, height=50):
    block = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    small_holes = s3d.grid(1, 2, 0, 34.8).turn(rx=90).move(x=-55, z=5)
    s3d.hole(block, 4, on=small_holes)
    bore = s3d.extrude("bore_tool", s3d.circle(20), 100, both=True)
    bore = s3d.at(bore, x=-25, y=5, z=5, ry=90)
    s3d.cut(block, bore)
    return block
