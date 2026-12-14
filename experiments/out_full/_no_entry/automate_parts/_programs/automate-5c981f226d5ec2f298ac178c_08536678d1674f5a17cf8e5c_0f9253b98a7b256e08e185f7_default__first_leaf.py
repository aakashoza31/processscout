import math

import sand3d as s3d


def first_leaf_alone():
    b0 = first_leaf_body()
    return s3d.assembly("first_leaf_alone", b0)


def first_leaf_body():
    return s3d.group(
        "first_leaf_body",
        s3d.transform(first_leaf("first_leaf"), x=0, y=0, z=100, rx=0, ry=0, rz=0),
    )


def first_leaf(name, length=1000, thickness=20, height=200):
    leaf = s3d.extrude(name, s3d.rect(length, thickness), height, both=True)
    s3d.hole(leaf, 8, on=s3d.local(leaf, -491, 0, 75), depth=50)
    return leaf
