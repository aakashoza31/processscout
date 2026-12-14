import math

import sand3d as s3d


def metal_rail_alone():
    b0 = metal_rail_body()
    return s3d.assembly("metal_rail_alone", b0)


def metal_rail_body():
    return s3d.group(
        "metal_rail_body",
        s3d.transform(metal_rail("metal_rail"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def metal_rail(name):
    length = 1066.8
    width = 25.4
    thickness = 3.18
    section = s3d.poly(
        [
            (-width / 2, -width / 2),
            (width / 2, -width / 2),
            (width / 2, -width / 2 + thickness),
            (-width / 2 + thickness, -width / 2 + thickness),
            (-width / 2 + thickness, width / 2),
            (-width / 2, width / 2),
        ]
    )
    rail = s3d.extrude(name, section, length, both=True)
    rail = s3d.transform(rail, rx=90)
    s3d.hole(rail, 5, depth=thickness, on=s3d.grid(1, 46, 0, 22.5).move(x=-width / 2, z=0))
    return rail
