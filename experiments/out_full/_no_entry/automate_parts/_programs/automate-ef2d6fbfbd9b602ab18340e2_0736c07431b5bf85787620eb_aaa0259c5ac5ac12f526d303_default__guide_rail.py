import math

import sand3d as s3d


def guide_rail_alone():
    b0 = guide_rail_body()
    return s3d.assembly("guide_rail_alone", b0)


def guide_rail_body():
    return s3d.group(
        "guide_rail_body",
        s3d.transform(guide_rail("guide_rail"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def guide_rail(name, width=14, length=1420, height=25):
    rail = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    return rail
