import math

import sand3d as s3d


def linear_guide_rail_alone():
    b0 = linear_guide_rail_body()
    return s3d.assembly("linear_guide_rail_alone", b0)


def linear_guide_rail_body():
    return s3d.group(
        "linear_guide_rail_body",
        s3d.transform(linear_guide_rail("linear_guide_rail"), x=0, y=0, z=50.59, rx=0, ry=0, rz=0),
    )


def linear_guide_rail(name, length=1178, width=134.13, height=101.18):
    half_w = width / 2
    half_h = height / 2
    top_w = width * 0.62
    radius = height * 0.09
    section = s3d.poly(
        [(half_h, -half_w), (half_h, half_w), (-half_h, top_w / 2), (-half_h, -top_w / 2)],
        fillet=radius,
    )
    rail = s3d.extrude(name, section, length, both=True)
    return s3d.at(rail, ry=90)
