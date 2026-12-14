import math

import sand3d as s3d


def clamp_block_alone():
    b0 = clamp_block_body()
    return s3d.assembly("clamp_block_alone", b0)


def clamp_block_body():
    return s3d.group(
        "clamp_block_body",
        s3d.transform(clamp_block("clamp_block"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def clamp_block(name, width=42.15, depth=39, height=20, bore_d=29):
    profile = s3d.poly(
        [
            (8.37, depth / 2),
            (-8.37, depth / 2),
            (-8.37, 14.5),
            (-12.8, 17.0),
            (-width / 2, 2.6),
            (-16.8, 0),
            (-width / 2, -2.6),
            (-12.8, -17.0),
            (-8.37, -14.5),
            (-8.37, -depth / 2),
            (8.37, -depth / 2),
            (8.37, -14.5),
            (12.8, -17.0),
            (width / 2, -2.6),
            (16.8, 0),
            (width / 2, 2.6),
            (12.8, 17.0),
            (8.37, 14.5),
        ]
    )
    block = s3d.extrude(name, profile, height, both=True)
    s3d.hole(block, bore_d)
    return block
