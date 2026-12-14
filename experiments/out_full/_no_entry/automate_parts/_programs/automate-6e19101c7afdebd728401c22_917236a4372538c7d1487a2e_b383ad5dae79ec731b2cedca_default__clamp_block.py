import math

import sand3d as s3d


def clamp_block_alone():
    b0 = clamp_block_body()
    return s3d.assembly("clamp_block_alone", b0)


def clamp_block_body():
    return s3d.group(
        "clamp_block_body",
        s3d.transform(clamp_block("clamp_block"), x=0, y=0, z=35.05, rx=0, ry=0, rz=0),
    )


def clamp_block(name, w=128.21, d=81.18, h=70.09, end_w=122.32, draft_angle=3):
    inset = (w - end_w) / 2
    draft_length = inset / math.tan(math.radians(draft_angle))
    block = s3d.extrude(name, s3d.rect(w, h), draft_length, taper=draft_angle)
    block = s3d.at(block, rx=-90, y=-d / 2)
    end = s3d.extrude("straight", s3d.rect(end_w, h - 2 * inset), d - draft_length)
    end = s3d.at(end, rx=-90, y=-d / 2 + draft_length)
    return s3d.join(block, end)
