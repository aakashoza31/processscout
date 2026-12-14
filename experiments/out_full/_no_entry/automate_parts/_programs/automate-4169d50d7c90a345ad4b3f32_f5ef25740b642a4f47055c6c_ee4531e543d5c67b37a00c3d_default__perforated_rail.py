import math

import sand3d as s3d


def perforated_rail_alone():
    b0 = perforated_rail_body()
    return s3d.assembly("perforated_rail_alone", b0)


def perforated_rail_body():
    return s3d.group(
        "perforated_rail_body",
        s3d.transform(perforated_rail("perforated_rail"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def perforated_rail(name, length=400, width=22.65, thickness=6, hole_d=10, pitch=30.5):
    rail = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    holes = s3d.grid(13, 1, pitch)
    s3d.hole(rail, hole_d, on=holes)
    return rail
