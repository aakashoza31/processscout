import math

import sand3d as s3d


def bearing_block_alone():
    b0 = bearing_block_body()
    return s3d.assembly("bearing_block_alone", b0)


def bearing_block_body():
    return s3d.group(
        "bearing_block_body",
        s3d.transform(bearing_block("bearing_block"), x=0, y=0, z=30, rx=0, ry=0, rz=0),
    )


def bearing_block(name, w=60, depth=20, h=60, bore_d=30):
    block = s3d.extrude(name, s3d.rect(w, depth), h, both=True)
    bore_frame = s3d.Frame((0, 0, 0), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(block, bore_d, on=bore_frame)
    return block
