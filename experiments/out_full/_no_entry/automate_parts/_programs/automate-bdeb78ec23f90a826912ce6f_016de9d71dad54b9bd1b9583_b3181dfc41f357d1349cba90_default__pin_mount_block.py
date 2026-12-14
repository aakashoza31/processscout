import math

import sand3d as s3d


def pin_mount_block_alone():
    b0 = pin_mount_block_body()
    return s3d.assembly("pin_mount_block_alone", b0)


def pin_mount_block_body():
    return s3d.group(
        "pin_mount_block_body",
        s3d.transform(pin_mount_block("pin_mount_block"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def pin_mount_block(name, w=50.8, overall_d=63.5, h=50.8, pin_d=12.7, pin_l=12.7, bore_d=2.54):
    d = overall_d - pin_l
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    block = s3d.at(block, y=-pin_l / 2)
    pin = s3d.extrude("pin", s3d.circle(pin_d), pin_l, both=True)
    pin = s3d.at(pin, x=0, y=overall_d / 2 - pin_l / 2, z=0, rx=-90)
    s3d.join(block, pin)
    bore_frame = s3d.Frame((0, overall_d / 2, 0), normal=(0, 1, 0))
    s3d.hole(block, bore_d, depth=pin_l, on=bore_frame)
    return block
