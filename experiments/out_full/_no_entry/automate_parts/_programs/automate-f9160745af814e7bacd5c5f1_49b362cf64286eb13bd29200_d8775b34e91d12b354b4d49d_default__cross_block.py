import math

import sand3d as s3d


def cross_block_alone():
    b0 = cross_block_body()
    return s3d.assembly("cross_block_alone", b0)


def cross_block_body():
    return s3d.group(
        "cross_block_body",
        s3d.transform(cross_block("cross_block"), x=0, y=0, z=3.5, rx=0, ry=0, rz=0),
    )


def cross_block(name, x=7, y=11, z=7, bore_d=3, bore_offset=2):
    block = s3d.extrude(name, s3d.rect(x, y), z, both=True)
    s3d.hole(block, bore_d, on=s3d.local(block, y=bore_offset))
    s3d.hole(block, bore_d, on=s3d.local(block, x=0, y=-bore_offset, rx=0, ry=90))
    return block
