import math

import sand3d as s3d


def flower_gear_alone():
    b0 = flower_gear_body()
    return s3d.assembly("flower_gear_alone", b0)


def flower_gear_body():
    return s3d.group(
        "flower_gear_body",
        s3d.transform(flower_gear("flower_gear"), x=0, y=0, z=16.18, rx=0, ry=0, rz=0),
    )


def flower_gear(
    name,
    thickness=3.1,
    outer_d=13.99,
    outer_r=11.09,
    tip_r=17.5,
    bore_d=11,
    round_d=7.8,
    round_r=10.09,
    leaf_d=8.84,
    leaf_r=11.41,
    leaf_tip=15.2,
):
    body = s3d.extrude(name, s3d.circle(bore_d * 2), thickness, both=True)
    petal = lens("petal", outer_d, outer_r, tip_r, thickness)
    s3d.join(body, s3d.at(petal, on=s3d.ring(8, 0, start=22.5)))
    s3d.hole(body, bore_d)
    s3d.hole(body, round_d, on=s3d.ring(4, round_r, start=67.5))
    leaf = lens("leaf", leaf_d, leaf_r, leaf_tip, thickness * 2)
    s3d.cut(body, s3d.at(leaf, on=s3d.ring(4, 0, start=22.5)))
    return s3d.at(body, rx=90)


def lens(name, diameter, radius, tip, thickness):
    cx = (tip * tip + radius * radius - (diameter / 2) ** 2) / (2 * tip)
    cy = math.sqrt(radius * radius - cx * cx)
    half = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), x=cx, y=cy)
    other = s3d.transform(s3d.copy(half), mirror="y")
    return s3d.intersect(half, other)
