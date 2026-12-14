import math

import sand3d as s3d


def piano_hinge_alone():
    b0 = piano_hinge_body()
    return s3d.assembly("piano_hinge_alone", b0)


def piano_hinge_body():
    return s3d.group(
        "piano_hinge_body",
        s3d.transform(piano_hinge("piano_hinge"), x=0, y=0, z=7.94, rx=0, ry=0, rz=0),
    )


def piano_hinge(name, length=304.8, thickness=3.18, width=15.88, pitch=12.7):
    leaf = s3d.extrude(name, s3d.rect(length, thickness), width, both=True)
    s3d.hole(leaf, 1.59, on=s3d.grid(24, 1, pitch).move(z=width / 2 - 6.35))
    return leaf
