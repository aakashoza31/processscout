import math

import sand3d as s3d


def guide_block_alone():
    b0 = guide_block_body()
    return s3d.assembly("guide_block_alone", b0)


def guide_block_body():
    return s3d.group(
        "guide_block_body",
        s3d.transform(guide_block("guide_block"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def guide_block(
    name, w=38.1, length=101.6, h=38.1, bore_d=17.46, small_d=4.76, pitch=34.92, clip=6.5
):
    x = w / 2
    y = length / 2
    outline = s3d.poly([(-x, -y), (x, -y), (x, y - clip), (x - clip, y), (-x, y)])
    block = s3d.extrude(name, outline, h, both=True)
    bore_face = s3d.Frame(origin=(-x, 0, 0), normal=(1, 0, 0), up=(0, 1, 0))
    small_frames = [
        s3d.Frame(origin=(-x, -pitch, 0), normal=(1, 0, 0), up=(0, 1, 0)),
        s3d.Frame(origin=(-x, pitch, 0), normal=(1, 0, 0), up=(0, 1, 0)),
    ]
    s3d.hole(block, bore_d, on=bore_face)
    s3d.hole(block, small_d, on=small_frames)
    return block
