import math

import sand3d as s3d


def clamp_block_alone():
    b0 = clamp_block_body()
    return s3d.assembly("clamp_block_alone", b0)


def clamp_block_body():
    return s3d.group(
        "clamp_block_body",
        s3d.transform(clamp_block("clamp_block"), x=0, y=0, z=76.2, rx=0, ry=0, rz=0),
    )


def clamp_block(name, w=25.4, d=101.6, h=152.4, bore_d=12.7):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    plane = s3d.Frame((0, 0, -h / 6), normal=(1, 0, 0), up=(0, 0, 1))
    bores = s3d.grid(2, 1, d / 2, on=plane)
    s3d.hole(block, bore_d, on=bores)
    return block
