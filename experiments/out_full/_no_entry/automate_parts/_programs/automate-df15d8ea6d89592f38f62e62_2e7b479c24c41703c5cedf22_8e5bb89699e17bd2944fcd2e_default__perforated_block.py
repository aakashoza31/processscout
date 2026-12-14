import math

import sand3d as s3d


def perforated_block_alone():
    b0 = perforated_block_body()
    return s3d.assembly("perforated_block_alone", b0)


def perforated_block_body():
    return s3d.group(
        "perforated_block_body",
        s3d.transform(perforated_block("perforated_block"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def perforated_block(name, w=17, d=12, h=25, bore_d=2.4, counter_d=4.4, counter_depth=2):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    counterbore(block, -4, 6.08, d, bore_d, counter_d, counter_depth)
    counterbore(block, 0, 8.84, d, bore_d, counter_d, counter_depth)
    counterbore(block, 0, 0.87, d, bore_d, counter_d, counter_depth)
    counterbore(block, 4.31, -4.04, d, bore_d, counter_d, counter_depth)
    counterbore(block, -4.02, -6.79, d, bore_d, counter_d, counter_depth)
    return block


def counterbore(block, x, z, depth, bore_d, counter_d, counter_depth):
    return s3d.hole(
        block,
        bore_d,
        depth=depth,
        cbore=(counter_d, counter_depth),
        on=s3d.local(block, x=x, y=-depth / 2, z=z, rx=90),
    )
