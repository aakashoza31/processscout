import math

import sand3d as s3d


def support_block_alone():
    b0 = support_block_body()
    return s3d.assembly("support_block_alone", b0)


def support_block_body():
    return s3d.group(
        "support_block_body",
        s3d.transform(support_block("support_block"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def support_block(name, d=57.74, h=30, opening=10.1, bore_d=20, bore_depth=6):
    body = s3d.extrude(name, s3d.polygon(6, d), h, both=True)
    square_recess(body, opening)
    underside_bore(body, bore_d, bore_depth)
    return body


def square_recess(body, width):
    return s3d.pocket(body, s3d.rect(width, width), depth=width, on=body.face("top"))


def underside_bore(body, diameter, depth):
    return s3d.hole(body, diameter, depth=depth, on=body.face("bottom"))
