import math

import sand3d as s3d


def bored_block_alone():
    b0 = bored_block_body()
    return s3d.assembly("bored_block_alone", b0)


def bored_block_body():
    return s3d.group(
        "bored_block_body",
        s3d.transform(bored_block("bored_block"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def bored_block(name, width=40, depth=25, height=40, bore_d=10.58):
    block = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    s3d.hole(block, bore_d, on=s3d.local(block, rx=90))
    return block
