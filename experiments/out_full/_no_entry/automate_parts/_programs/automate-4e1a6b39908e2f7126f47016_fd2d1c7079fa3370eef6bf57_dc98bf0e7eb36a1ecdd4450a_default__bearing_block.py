import math

import sand3d as s3d


def bearing_block_alone():
    b0 = bearing_block_body()
    return s3d.assembly("bearing_block_alone", b0)


def bearing_block_body():
    return s3d.group(
        "bearing_block_body",
        s3d.transform(bearing_block("bearing_block"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def bearing_block(name, w=48.54, d=40.66, h=25.4, bore_d=19.05, bore_y=2.52):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(block, bore_d, on=(0, bore_y))
    return block
