import math

import sand3d as s3d


def v_block_alone():
    b0 = v_block_body()
    return s3d.assembly("v_block_alone", b0)


def v_block_body():
    return s3d.group(
        "v_block_body",
        s3d.transform(v_block("v_block"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def v_block(name, w=60, length=160, h=40, bore_d=10, bore_depth=9, groove_w=40):
    block = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    groove = s3d.extrude(
        "groove",
        s3d.poly([(-groove_w / 2, h / 2), (groove_w / 2, h / 2), (0, 0)]),
        length,
        both=True,
    )
    groove = s3d.at(groove, rx=90)
    s3d.cut(block, groove)
    s3d.hole(block, bore_d, depth=bore_depth, on=s3d.grid(1, 2, 0, 80).move(z=-h / 2))
    return block
