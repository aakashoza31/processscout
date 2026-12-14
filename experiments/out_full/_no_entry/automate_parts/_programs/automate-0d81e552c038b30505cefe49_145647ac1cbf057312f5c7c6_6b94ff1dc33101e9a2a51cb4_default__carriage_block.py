import math

import sand3d as s3d


def carriage_block_alone():
    b0 = carriage_block_body()
    return s3d.assembly("carriage_block_alone", b0)


def carriage_block_body():
    return s3d.group(
        "carriage_block_body",
        s3d.transform(carriage_block("carriage_block"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def carriage_block(name, w=80, d=20, h=50, bore_d=15.4, spacing=56.6, notch_h=10):
    profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (w / 2, -d / 2),
            (w / 2, d / 2),
            (w / 2 / 2, d / 2),
            (w / 2 / 2, -d / 2 + notch_h),
            (-w / 2 / 2, -d / 2 + notch_h),
            (-w / 2 / 2, d / 2),
            (-w / 2, d / 2),
        ]
    )
    block = s3d.extrude(name, profile, h, both=True)
    s3d.hole(block, bore_d, on=s3d.grid(2, 1, spacing), depth=h)
    return block
