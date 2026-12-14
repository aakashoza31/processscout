import math

import sand3d as s3d


def inner_guide_rail_alone():
    b0 = inner_guide_rail_body()
    return s3d.assembly("inner_guide_rail_alone", b0)


def inner_guide_rail_body():
    return s3d.group(
        "inner_guide_rail_body",
        s3d.transform(inner_guide_rail("inner_guide_rail"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def inner_guide_rail(name, length=200, depth=10.2, height=40):
    rail = s3d.extrude(name, s3d.rect(length, height), depth, both=True)
    s3d.hole(rail, 2.5, depth=depth, on=s3d.grid(2, 1, 180).move(y=16))
    s3d.hole(rail, 2.5, depth=depth, on=s3d.grid(2, 1, 180).move(y=-16))
    s3d.hole(rail, 4, depth=depth, on=s3d.grid(2, 1, 180))
    tall = s3d.at(s3d.extrude("tall_opening", s3d.rect(9, 29), depth + 1, both=True), x=-55)
    upper = s3d.at(s3d.extrude("upper_opening", s3d.rect(10, 4), depth + 1, both=True), x=-25, y=16)
    lower = s3d.at(s3d.extrude("lower_opening", s3d.rect(10, 4), depth + 1, both=True), x=20, y=-16)
    s3d.cut(rail, tall, upper, lower)
    return s3d.at(rail, rx=90)
