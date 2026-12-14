import math

import sand3d as s3d


def right_hinge_leaf_alone():
    b0 = right_hinge_leaf_body()
    return s3d.assembly("right_hinge_leaf_alone", b0)


def right_hinge_leaf_body():
    return s3d.group(
        "right_hinge_leaf_body",
        s3d.transform(right_hinge_leaf("right_hinge_leaf"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def right_hinge_leaf(name, width=16.01, depth=2, height=20, bore=1.5, pitch=10):
    left = -width / 2
    tip = width / 2 - depth / 2
    root = tip - pitch / 2
    plate = round_leaf(name, left, root, depth, height)
    plate = s3d.at(plate, z=-height / 2)
    knuckle = round_leaf("knuckle", root - depth / 2, tip, depth, pitch / 2)
    s3d.hole(knuckle, bore, on=(tip, 0))
    frames = s3d.grid(
        1,
        2,
        0,
        pitch,
        on=s3d.Frame((0, 0, -height / 2 + pitch / 2), normal=(0, -1, 0), up=(0, 0, 1)),
    )
    knuckles = s3d.at(knuckle, on=frames, rx=-90)
    return s3d.join(plate, knuckles)


def round_leaf(name, left, end, thickness, length):
    radius = thickness / 2
    outline = s3d.poly(
        [
            (left, -radius),
            (end, -radius),
            s3d.arc(center=(end, 0), r=radius, start=270, end=450),
            (left, radius),
        ]
    )
    return s3d.extrude(name, outline, length)
