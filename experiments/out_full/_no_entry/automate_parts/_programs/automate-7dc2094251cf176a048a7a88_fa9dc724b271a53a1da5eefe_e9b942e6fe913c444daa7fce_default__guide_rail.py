import math

import sand3d as s3d


def guide_rail_alone():
    b0 = guide_rail_body()
    return s3d.assembly("guide_rail_alone", b0)


def guide_rail_body():
    return s3d.group(
        "guide_rail_body",
        s3d.transform(guide_rail("guide_rail"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def guide_rail(name, width=25.4, length=419.1, height=101.6):
    rail = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    drill_holes(rail, width)
    return rail


def drill_holes(rail, width):
    diameter = width / 2
    left = s3d.local(rail, x=-width / 2, y=-133.35, ry=90)
    right = s3d.local(rail, x=-width / 2, y=158.75, ry=90)
    s3d.hole(rail, diameter, on=s3d.grid(2, 1, 50.8, on=left))
    s3d.hole(rail, diameter, on=s3d.grid(2, 1, 50.8, on=right))
