import math

import sand3d as s3d


def slide_block_alone():
    b0 = slide_block_body()
    return s3d.assembly("slide_block_alone", b0)


def slide_block_body():
    return s3d.group(
        "slide_block_body",
        s3d.transform(slide_block("slide_block"), x=0, y=0, z=27.18, rx=0, ry=0, rz=0),
    )


def slide_block(name, x=62.2, y=56.45, z=54.36, bore_d=26.28):
    block = s3d.extrude(name, s3d.rect(x, y), z, both=True)
    s3d.hole(block, bore_d, on=(5.7, -2.83))
    s3d.fillet(block, 5.08, edges="top")
    return block
