import math

import sand3d as s3d


def guide_block_alone():
    b0 = guide_block_body()
    return s3d.assembly("guide_block_alone", b0)


def guide_block_body():
    return s3d.group(
        "guide_block_body",
        s3d.transform(guide_block("guide_block"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def guide_block(name, w=40, d=50, h=30, wall=10, ear_d=10, bore_d=5):
    block = s3d.at(s3d.extrude(name, s3d.rect(w - wall, d), h, both=True), x=wall / 2)
    block = guide_slot(block, wall, d - wall, h, wall / 2, -wall / 2)
    ear = guide_ear("ear", ear_d, d, -w / 2 + ear_d / 2)
    block = s3d.join(block, ear)
    block = guide_bore(block, bore_d, -w / 2 + ear_d / 2)
    return block


def guide_slot(block, width, length, height, x, y):
    tool = s3d.at(s3d.extrude("slot", s3d.rect(width, length), height, both=True), x=x, y=y)
    return s3d.cut(block, tool)


def guide_ear(name, diameter, length, x):
    ear = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), x=x, rx=90)
    neck = s3d.at(
        s3d.extrude("neck", s3d.rect(diameter / 2, length), diameter, both=True), x=x + diameter / 4
    )
    return s3d.join(ear, neck)


def guide_bore(block, diameter, x):
    return s3d.hole(block, diameter, on=s3d.Frame((x, 0, 0), normal=(0, 1, 0)))
