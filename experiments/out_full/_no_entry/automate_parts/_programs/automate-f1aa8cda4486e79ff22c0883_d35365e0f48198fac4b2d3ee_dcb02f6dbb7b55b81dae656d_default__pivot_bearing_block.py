import math

import sand3d as s3d


def pivot_bearing_block_alone():
    b0 = pivot_bearing_block_body()
    return s3d.assembly("pivot_bearing_block_alone", b0)


def pivot_bearing_block_body():
    return s3d.group(
        "pivot_bearing_block_body",
        s3d.transform(pivot_bearing_block("pivot_bearing_block"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def pivot_bearing_block(name, w=20, d=15, h=20, bore_d=6):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    drill_bore(block, bore_d)
    return block


def drill_bore(block, bore_d):
    s3d.hole(block, bore_d, on=s3d.local(block, rx=90))
