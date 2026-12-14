import math

import sand3d as s3d


def control_handle_alone():
    b0 = control_handle_body()
    return s3d.assembly("control_handle_alone", b0)


def control_handle_body():
    return s3d.group(
        "control_handle_body",
        s3d.transform(control_handle("control_handle"), x=0, y=0, z=116.44, rx=0, ry=0, rz=0),
    )


def control_handle(
    name,
    width=205.33,
    depth=75.09,
    height=232.88,
    rod=12.7,
    stem_x=4.52,
    knee_z=29.6,
    grip_start=35.6,
    grip_corner=83.3,
    grip_end=47.7,
):
    radius = rod / 2
    top = height / 2 - radius
    left = -width / 2 + radius
    right = width / 2 - radius
    stem = bent_stem(name, left, -top, stem_x, knee_z, top, grip_start, rod)
    grip = open_grip("grip", grip_start, grip_corner, grip_end, right, depth / 2 - radius, top, rod)
    return s3d.join(stem, grip)


def bent_stem(name, left, bottom, x, knee, top, end, d):
    return s3d.wire(
        name, [(left, 0, bottom), (x, 0, knee), (x, 0, top), (end, 0, top)], d, fillet=d / 2
    )


def open_grip(name, start, corner, end, right, half_depth, z, d):
    return s3d.wire(
        name,
        [
            (start, 0, z),
            (corner, half_depth, z),
            (right, half_depth - d / 2, z),
            (right, -half_depth + d / 2, z),
            (corner, -half_depth, z),
            (end, -d / 2, z),
        ],
        d,
    )
