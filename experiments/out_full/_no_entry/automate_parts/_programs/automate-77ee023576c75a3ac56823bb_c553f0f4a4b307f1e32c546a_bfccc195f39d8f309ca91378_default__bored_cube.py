import math

import sand3d as s3d


def bored_cube_alone():
    b0 = bored_cube_body()
    return s3d.assembly("bored_cube_alone", b0)


def bored_cube_body():
    return s3d.group(
        "bored_cube_body",
        s3d.transform(bored_cube("bored_cube"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def bored_cube(name, size=40, bore_d=10):
    block = s3d.extrude(name, s3d.rect(size, size), size, both=True)
    return cross_bores(block, bore_d)


def cross_bores(block, diameter):
    s3d.hole(block, diameter, on=s3d.bbox(block, "+X"))
    s3d.hole(block, diameter, on=s3d.bbox(block, "+Y"))
    s3d.hole(block, diameter, on=s3d.bbox(block, "+Z"))
    return block
