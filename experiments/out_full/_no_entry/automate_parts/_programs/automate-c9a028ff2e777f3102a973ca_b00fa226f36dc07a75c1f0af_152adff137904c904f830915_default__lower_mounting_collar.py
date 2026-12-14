import math

import sand3d as s3d


def lower_mounting_collar_alone():
    b0 = lower_mounting_collar_body()
    return s3d.assembly("lower_mounting_collar_alone", b0)


def lower_mounting_collar_body():
    return s3d.group(
        "lower_mounting_collar_body",
        s3d.transform(
            lower_mounting_collar("lower_mounting_collar"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0
        ),
    )


def lower_mounting_collar(
    name,
    outer_d=57.15,
    inner_d=40.89,
    thick=12.7,
    counter_d=50.8,
    counter_depth=4.7625,
    length=66.675,
):
    axis_y = length / 2 - outer_d / 2
    body = s3d.at(s3d.extrude(name, s3d.circle(outer_d), thick, both=True), y=axis_y)
    body = add_fork(body, thick, length)
    body = collar_bores(body, inner_d, counter_d, counter_depth, thick, axis_y)
    return body


def add_fork(body, thick, length):
    outer_x = thick / 2
    inner_x = thick / 4
    tip_inner = thick * 3 / 8
    tip_y = -length / 2
    shoulder_y = tip_y + thick / 2
    root_y = -thick
    outline = s3d.poly(
        [
            (inner_x, root_y),
            (outer_x, root_y),
            (outer_x, tip_y),
            (tip_inner, tip_y),
            (tip_inner, shoulder_y),
            (inner_x, shoulder_y),
        ]
    )
    half = s3d.extrude("fork", outline, thick, both=True)
    twin = s3d.transform(s3d.copy(half), mirror="x")
    return s3d.join(body, half, twin)


def collar_bores(body, inner_d, counter_d, depth, thick, axis_y):
    top = s3d.Frame((0, axis_y, thick / 2))
    bottom = s3d.Frame((0, axis_y, -thick / 2), normal=(0, 0, -1))
    s3d.hole(body, inner_d, on=top)
    s3d.hole(body, counter_d, depth=depth, on=top)
    s3d.hole(body, counter_d, depth=depth, on=bottom)
    return body
