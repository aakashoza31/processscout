import math

import sand3d as s3d


def hinge_leaf_alone():
    b0 = hinge_leaf_body()
    return s3d.assembly("hinge_leaf_alone", b0)


def hinge_leaf_body():
    return s3d.group(
        "hinge_leaf_body",
        s3d.transform(hinge_leaf("hinge_leaf"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def hinge_leaf(name, length=250, thickness=4, height=20, bore_d=8, end_pitch=115):
    leaf = s3d.extrude(name, s3d.rect(length, height), thickness)
    leaf = s3d.at(leaf, z=-thickness / 2)
    s3d.hole(leaf, bore_d, on=s3d.grid(3, 1, end_pitch))
    leaf = s3d.at(leaf, rx=90)
    return s3d.at(leaf, y=2, z=0)
