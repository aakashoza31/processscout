import math

import sand3d as s3d


def carriage_block_alone():
    b0 = carriage_block_body()
    return s3d.assembly("carriage_block_alone", b0)


def carriage_block_body():
    return s3d.group(
        "carriage_block_body",
        s3d.transform(carriage_block("carriage_block"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def carriage_block(name, length=101.6, width=50.8, height=50.8, bore_d=26.99):
    block = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    frames = s3d.grid(2, 1, length / 2, on=block.face("+Y"))
    s3d.hole(block, bore_d, on=frames)
    return block
