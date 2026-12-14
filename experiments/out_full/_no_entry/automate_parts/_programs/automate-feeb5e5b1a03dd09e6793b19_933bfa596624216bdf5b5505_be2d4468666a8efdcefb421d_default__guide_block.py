import math

import sand3d as s3d


def guide_block_alone():
    b0 = guide_block_body()
    return s3d.assembly("guide_block_alone", b0)


def guide_block_body():
    return s3d.group(
        "guide_block_body",
        s3d.transform(guide_block("guide_block"), x=0, y=0, z=26.75, rx=0, ry=0, rz=0),
    )


def guide_block(name, w=53.54, d=53.52, h=53.51, bore_d=6.35):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(block, bore_d, on=s3d.Frame((0, -1.1, -0.42), normal=(1, 0, 0)))
    return block
