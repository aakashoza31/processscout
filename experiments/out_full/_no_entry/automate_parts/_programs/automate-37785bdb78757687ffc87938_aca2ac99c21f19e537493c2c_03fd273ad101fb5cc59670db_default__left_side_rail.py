import math

import sand3d as s3d


def left_side_rail_alone():
    b0 = left_side_rail_body()
    return s3d.assembly("left_side_rail_alone", b0)


def left_side_rail_body():
    return s3d.group(
        "left_side_rail_body",
        s3d.transform(left_side_rail("left_side_rail"), x=0, y=0, z=825.5, rx=0, ry=0, rz=0),
    )


def left_side_rail(name, width=76.2, depth=101.6, length=1651):
    wall = width / 24
    corner = wall
    outer = s3d.extrude(name, s3d.rect(width, depth), length, both=True)
    inner = s3d.extrude(
        "inner", s3d.rect(width - 2 * wall, depth - 2 * wall, r=corner), length + 2, both=True
    )
    return s3d.cut(outer, inner)
