import math

import sand3d as s3d


def right_hinge_leaf_alone():
    b0 = right_hinge_leaf_body()
    return s3d.assembly("right_hinge_leaf_alone", b0)


def right_hinge_leaf_body():
    return s3d.group(
        "right_hinge_leaf_body",
        s3d.transform(right_hinge_leaf("right_hinge_leaf"), x=0, y=0, z=3.9, rx=0, ry=0, rz=0),
    )


def right_hinge_leaf(
    name, w=29.31, length=2438.4, thick=1.524, barrel_d=7.81, pitch=50.8, barrel_len=25.4
):
    leaf = s3d.extrude(name, s3d.rect(w, length), thick, both=True)
    leaf = s3d.at(leaf, z=-3.145)
    barrel = s3d.at(s3d.cylinder("barrel", barrel_d, barrel_len), x=10.75, rx=90)
    frames = s3d.grid(1, 48, 0, pitch)
    barrels = s3d.at(barrel, on=frames)
    s3d.join(leaf, barrels)
    return leaf
