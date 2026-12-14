import math

import sand3d as s3d


def guide_block_alone():
    b0 = guide_block_body()
    return s3d.assembly("guide_block_alone", b0)


def guide_block_body():
    return s3d.group(
        "guide_block_body",
        s3d.transform(guide_block("guide_block"), x=0, y=0, z=28.93, rx=0, ry=0, rz=0),
    )


def guide_block(name, w=19.97, d=25, h=57.85, slot_d=15, slot_l=51.07):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    opening = s3d.extrude("opening", s3d.slot(slot_l, slot_d), d, both=True)
    opening = s3d.at(opening, rx=90, ry=90, z=0.055)
    s3d.cut(block, opening)
    return block
