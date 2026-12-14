import math

import sand3d as s3d


def mounting_rail_alone():
    b0 = mounting_rail_body()
    return s3d.assembly("mounting_rail_alone", b0)


def mounting_rail_body():
    return s3d.group(
        "mounting_rail_body",
        s3d.transform(mounting_rail("mounting_rail"), x=0, y=0, z=4.5, rx=0, ry=0, rz=0),
    )


def mounting_rail(name, length=300, width=30, thickness=9, hole_d=5):
    rail = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(rail, hole_d, on=s3d.grid(19, 1, length / 20))
    return rail
