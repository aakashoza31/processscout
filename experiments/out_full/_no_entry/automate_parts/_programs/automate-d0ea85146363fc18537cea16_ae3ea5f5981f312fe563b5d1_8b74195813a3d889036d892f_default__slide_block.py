import math

import sand3d as s3d


def slide_block_alone():
    b0 = slide_block_body()
    return s3d.assembly("slide_block_alone", b0)


def slide_block_body():
    return s3d.group(
        "slide_block_body",
        s3d.transform(slide_block("slide_block"), x=0, y=0, z=21.02, rx=0, ry=0, rz=0),
    )


def slide_block(name, w=37.77, d=25, h=42.05):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(block, 8, on=s3d.local(block, 7.2, 0, 11.1, rx=90), depth=d)
    return block
