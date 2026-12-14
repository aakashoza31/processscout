import math

import sand3d as s3d


def bearing_block_alone():
    b0 = bearing_block_body()
    return s3d.assembly("bearing_block_alone", b0)


def bearing_block_body():
    return s3d.group(
        "bearing_block_body",
        s3d.transform(bearing_block("bearing_block"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def bearing_block(name, w=40, d=40, h=40, bore_d=20):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), d, both=True), rx=90)
    s3d.cut(block, bore)
    return block
