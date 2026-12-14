import math

import sand3d as s3d


def guide_rail_alone():
    b0 = guide_rail_body()
    return s3d.assembly("guide_rail_alone", b0)


def guide_rail_body():
    return s3d.group(
        "guide_rail_body",
        s3d.transform(guide_rail("guide_rail"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def guide_rail(name, width=25.4, length=761.63, wall=3.17):
    outside = s3d.extrude(name, s3d.rect(width, width), length, both=True)
    inside = s3d.extrude(
        "core", s3d.rect(width - 2 * wall, width - 2 * wall), length + 2, both=True
    )
    outside = s3d.at(outside, rx=90)
    inside = s3d.at(inside, rx=90)
    return s3d.cut(outside, inside)
