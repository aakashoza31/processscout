import math

import sand3d as s3d


def side_rail_alone():
    b0 = side_rail_body()
    return s3d.assembly("side_rail_alone", b0)


def side_rail_body():
    return s3d.group(
        "side_rail_body",
        s3d.transform(side_rail("side_rail"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def side_rail(name, width=38.1, length=711.2, wall=2.286):
    outer = s3d.extrude("outer", s3d.rect(width, width, r=width / 8), length, both=True)
    inner_width = width - 2 * wall
    inner = s3d.extrude(
        "inner", s3d.rect(inner_width, inner_width, r=inner_width / 8), length + 2 * wall, both=True
    )
    rail = s3d.cut(outer, inner)
    return s3d.at(rail, rx=90)
