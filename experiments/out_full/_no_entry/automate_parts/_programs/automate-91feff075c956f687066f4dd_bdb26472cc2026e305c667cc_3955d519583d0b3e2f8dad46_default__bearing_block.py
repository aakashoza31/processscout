import math

import sand3d as s3d


def bearing_block_alone():
    b0 = bearing_block_body()
    return s3d.assembly("bearing_block_alone", b0)


def bearing_block_body():
    return s3d.group(
        "bearing_block_body",
        s3d.transform(bearing_block("bearing_block"), x=0, y=0, z=19.3, rx=0, ry=0, rz=0),
    )


def bearing_block(name, w=100, length=200, h=38.59, bore_d=20, bore_pitch=120, z_offset=0.7):
    block = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    bore_frames = [
        s3d.local(block, 0, bore_pitch / 2, -z_offset, ry=90),
        s3d.local(block, 0, -bore_pitch / 2, z_offset, ry=90),
    ]
    s3d.hole(block, bore_d, on=bore_frames)
    return block
