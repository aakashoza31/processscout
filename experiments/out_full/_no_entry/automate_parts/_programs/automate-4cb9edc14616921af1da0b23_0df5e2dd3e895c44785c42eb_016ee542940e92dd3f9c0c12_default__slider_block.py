import math

import sand3d as s3d


def slider_block_alone():
    b0 = slider_block_body()
    return s3d.assembly("slider_block_alone", b0)


def slider_block_body():
    return s3d.group(
        "slider_block_body",
        s3d.transform(slider_block("slider_block"), x=0, y=0, z=25.5, rx=0, ry=0, rz=0),
    )


def slider_block(name, w=65, d=60, h=51, shaft_d=25, shaft_l=25, bore_d=22):
    block_w = w - shaft_l
    block_x = -shaft_l / 2
    block = s3d.at(s3d.extrude(name, s3d.rect(block_w, d), h, both=True), x=block_x)
    block = through_bore(block, bore_d, block_x)
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.at(shaft, x=(w - shaft_l) / 2, ry=90)
    return s3d.join(block, shaft)


def through_bore(block, diameter, x):
    return s3d.hole(block, diameter, on=(x, 0))
