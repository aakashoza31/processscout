import math

import sand3d as s3d


def second_leaf_alone():
    b0 = second_leaf_body()
    return s3d.assembly("second_leaf_alone", b0)


def second_leaf_body():
    return s3d.group(
        "second_leaf_body",
        s3d.transform(second_leaf("second_leaf"), x=0, y=0, z=100, rx=0, ry=0, rz=0),
    )


def second_leaf(name, length=1000, thickness=20, height=200):
    leaf = s3d.extrude(name, s3d.rect(length, thickness), height, both=True)
    bore(leaf, length, thickness, height)
    return leaf


def bore(leaf, length, thickness, height):
    s3d.hole(leaf, thickness * 0 + 8, on=(-length / 2 + 9, 0), depth=height / 4)
