import math

import sand3d as s3d


def clamp_rail_alone():
    b0 = clamp_rail_body()
    return s3d.assembly("clamp_rail_alone", b0)


def clamp_rail_body():
    return s3d.group(
        "clamp_rail_body",
        s3d.transform(clamp_rail("clamp_rail"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def clamp_rail(name, width=12.7, length=330.2, height=101.6):
    rail = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    s3d.hole(rail, width / 2, on=s3d.Frame((0, -12.7, 0), normal=(1, 0, 0)))
    s3d.hole(rail, width, on=s3d.Frame((0, -152.4, 12.7), normal=(1, 0, 0)))
    return rail
