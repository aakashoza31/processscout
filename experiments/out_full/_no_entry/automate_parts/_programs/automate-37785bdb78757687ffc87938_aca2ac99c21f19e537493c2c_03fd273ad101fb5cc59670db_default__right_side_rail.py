import math

import sand3d as s3d


def right_side_rail_alone():
    b0 = right_side_rail_body()
    return s3d.assembly("right_side_rail_alone", b0)


def right_side_rail_body():
    return s3d.group(
        "right_side_rail_body",
        s3d.transform(right_side_rail("right_side_rail"), x=0, y=0, z=825.5, rx=0, ry=0, rz=0),
    )


def right_side_rail(name, w=76.2, d=101.6, h=1651):
    outer = s3d.extrude("outer", s3d.rect(w, d, r=3.175), h, both=True)
    inner = s3d.extrude("inner", s3d.rect(w - 6.35, d - 6.35, r=3.175), h + 2, both=True)
    rail = s3d.cut(outer, inner)
    return s3d.at(rail, z=0)
