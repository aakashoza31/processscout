import math

import sand3d as s3d


def left_guide_rail_alone():
    b0 = left_guide_rail_body()
    return s3d.assembly("left_guide_rail_alone", b0)


def left_guide_rail_body():
    return s3d.group(
        "left_guide_rail_body",
        s3d.transform(left_guide_rail("left_guide_rail"), x=0, y=0, z=609.6, rx=0, ry=0, rz=0),
    )


def left_guide_rail(name, width=63.5, height=63.5, length=1219.2):
    wall = width * 0.15
    profile = s3d.poly(
        [
            (-width / 2, -height / 2),
            (-width / 2 + wall, -height / 2),
            (-width / 2 + wall, height / 2 - wall),
            (width / 2, height / 2 - wall),
            (width / 2, height / 2),
            (-width / 2, height / 2),
        ]
    )
    rail = s3d.extrude(name, profile, length, both=True)
    return rail
