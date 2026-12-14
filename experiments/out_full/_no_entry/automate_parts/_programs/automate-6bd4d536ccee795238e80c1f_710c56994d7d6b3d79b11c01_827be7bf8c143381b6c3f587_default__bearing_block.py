import math

import sand3d as s3d


def bearing_block_alone():
    b0 = bearing_block_body()
    return s3d.assembly("bearing_block_alone", b0)


def bearing_block_body():
    return s3d.group(
        "bearing_block_body",
        s3d.transform(bearing_block("bearing_block"), x=0, y=0, z=31.75, rx=0, ry=0, rz=0),
    )


def bearing_block(name, w=63.5, length=269.3):
    block = s3d.extrude(name, s3d.rect(w, length), w, both=True)
    bore_d = 38.1
    bore_a = s3d.hole(block, bore_d, on=s3d.grid(1, 1).move(y=58.45))
    bore_b = s3d.hole(bore_a, bore_d, on=s3d.grid(1, 1).move(y=-58.45))
    bore_c = s3d.hole(bore_b, 6, on=s3d.grid(1, 1))
    return bore_c
