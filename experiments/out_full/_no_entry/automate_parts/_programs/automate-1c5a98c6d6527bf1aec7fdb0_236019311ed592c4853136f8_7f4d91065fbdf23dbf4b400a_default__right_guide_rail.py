import math

import sand3d as s3d


def right_guide_rail_alone():
    b0 = right_guide_rail_body()
    return s3d.assembly("right_guide_rail_alone", b0)


def right_guide_rail_body():
    return s3d.group(
        "right_guide_rail_body",
        s3d.transform(right_guide_rail("right_guide_rail"), x=0, y=0, z=609.6, rx=0, ry=0, rz=0),
    )


def right_guide_rail(name, w=63.5, d=63.5, length=1219.2):
    thickness = 9.525
    profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (-w / 2 + thickness, -d / 2),
            (-w / 2 + thickness, d / 2 - thickness),
            (w / 2, d / 2 - thickness),
            (w / 2, d / 2),
            (-w / 2, d / 2),
        ]
    )
    rail = s3d.extrude(name, profile, length, both=True)
    for_x = s3d.grid(
        1,
        4,
        0,
        length / 5,
        on=s3d.Frame((-w / 2 + thickness / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)),
    )
    for_y = s3d.grid(
        1,
        4,
        0,
        length / 5,
        on=s3d.Frame((0, d / 2 - thickness / 2, 0), normal=(0, 1, 0), up=(0, 0, 1)),
    )
    s3d.hole(rail, 6, on=for_x)
    s3d.hole(rail, 6, on=for_y)
    return rail
