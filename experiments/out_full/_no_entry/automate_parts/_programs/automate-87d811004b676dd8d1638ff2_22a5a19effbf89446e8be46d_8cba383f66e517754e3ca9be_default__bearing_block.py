import math

import sand3d as s3d


def bearing_block_alone():
    b0 = bearing_block_body()
    return s3d.assembly("bearing_block_alone", b0)


def bearing_block_body():
    return s3d.group(
        "bearing_block_body",
        s3d.transform(bearing_block("bearing_block"), x=0, y=0, z=44.45, rx=0, ry=0, rz=0),
    )


def bearing_block(name, w=50.8, d=63.5, h=88.9, bore_d=20.32, counter_d=25.4, bore_len=56.89):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(
        block,
        bore_d,
        on=s3d.local(block, 0, d / 2, 6.35, rx=-90),
        depth=bore_len,
        cbore=(counter_d, d / 2 - 26.67),
    )
    return block
