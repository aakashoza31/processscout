import math

import sand3d as s3d


def mounting_block_alone():
    b0 = mounting_block_body()
    return s3d.assembly("mounting_block_alone", b0)


def mounting_block_body():
    return s3d.group(
        "mounting_block_body",
        s3d.transform(mounting_block("mounting_block"), x=0, y=0, z=39.61, rx=0, ry=0, rz=0),
    )


def mounting_block(name, w=151.52, d=50.55, h=79.22, wall=10.16):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    return mounting_recess(block, w, d, h, wall)


def mounting_recess(block, w, d, h, wall):
    return s3d.pocket(
        block, s3d.rect(w - 2 * wall, h - 2 * wall), depth=d - wall, on=s3d.bbox(block, "-Y")
    )
