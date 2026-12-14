import math

import sand3d as s3d


def left_hinge_leaf_alone():
    b0 = left_hinge_leaf_body()
    return s3d.assembly("left_hinge_leaf_alone", b0)


def left_hinge_leaf_body():
    return s3d.group(
        "left_hinge_leaf_body",
        s3d.transform(left_hinge_leaf("left_hinge_leaf"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def left_hinge_leaf(name, w=16.01, t=2, h=20, pin_d=2, bore_d=1.5, knuckle_l=5, pitch=10):
    neck_w = w - 3 * pin_d - 0.01
    neck_x = -(w - neck_w) / 2
    leaf = s3d.at(s3d.extrude(name, s3d.rect(neck_w, t), h, both=True), x=neck_x)
    outer_x = w / 2 - pin_d / 2
    inner_x = pin_d / 2
    barrel = s3d.cylinder("barrel", pin_d, knuckle_l)
    s3d.hole(barrel, bore_d, on=(0, 0))
    for_x = w / 2 - pin_d
    tab = s3d.at(
        s3d.extrude("web", s3d.rect(for_x, t), knuckle_l, both=True), x=(inner_x + outer_x) / 2
    )
    upper = s3d.at(s3d.copy(tab), z=pitch * 0.75)
    lower = s3d.at(s3d.copy(tab), z=-pitch * 0.25)
    low_inner = s3d.at(s3d.copy(tab), x=inner_x / 2, z=-pitch * 0.75)
    high_inner = s3d.at(s3d.copy(tab), x=inner_x / 2, z=pitch * 0.25)
    outer = s3d.at(s3d.copy(barrel), x=outer_x, z=pitch * 0.75 - knuckle_l / 2)
    outer2 = s3d.at(s3d.copy(barrel), x=outer_x, z=-pitch * 0.25 - knuckle_l / 2)
    inner = s3d.at(s3d.copy(barrel), x=inner_x, z=-pitch * 0.75 - knuckle_l / 2)
    inner2 = s3d.at(s3d.copy(barrel), x=inner_x, z=pitch * 0.25 - knuckle_l / 2)
    s3d.join(leaf, upper, lower, low_inner, high_inner, outer, outer2, inner, inner2)
    return leaf
