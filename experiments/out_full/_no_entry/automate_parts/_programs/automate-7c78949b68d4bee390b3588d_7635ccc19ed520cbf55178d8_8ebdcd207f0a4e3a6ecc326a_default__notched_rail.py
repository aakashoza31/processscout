import math

import sand3d as s3d


def notched_rail_alone():
    b0 = notched_rail_body()
    return s3d.assembly("notched_rail_alone", b0)


def notched_rail_body():
    return s3d.group(
        "notched_rail_body",
        s3d.transform(notched_rail("notched_rail"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def notched_rail(name, length=2000, depth=50, height=100):
    rail = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    notch = s3d.at(
        s3d.extrude("notch", s3d.rect(depth, depth), height / 2, both=True), z=-height / 4
    )
    notches = s3d.at(notch, on=s3d.grid(2, 1, length * 0.775))
    s3d.cut(rail, notches)
    return rail
