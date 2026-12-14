import math

import sand3d as s3d


def bearing_block_alone():
    b0 = bearing_block_body()
    return s3d.assembly("bearing_block_alone", b0)


def bearing_block_body():
    return s3d.group(
        "bearing_block_body",
        s3d.transform(bearing_block("bearing_block"), x=0, y=0, z=55.01, rx=0, ry=0, rz=0),
    )


def bearing_block(
    name, width=121.04, depth=80, height=110.01, corner_r=10, bore_d=50, bore_depth=50, bore_x=5.99
):
    block = s3d.extrude(
        name, s3d.rect(width, height, r=corner_r), depth, both=True, on=s3d.Frame(normal=(0, -1, 0))
    )
    blind_bore(block, bore_d, bore_depth, bore_x)
    return block


def blind_bore(block, diameter, depth, x):
    return s3d.hole(block, diameter, depth=depth, on=s3d.bbox(block, "+Z").move(x=x))
