import math

import sand3d as s3d


def latch_housing_alone():
    b0 = latch_housing_body()
    return s3d.assembly("latch_housing_alone", b0)


def latch_housing_body():
    return s3d.group(
        "latch_housing_body",
        s3d.transform(latch_housing("latch_housing"), x=0, y=0, z=22.76, rx=0, ry=0, rz=0),
    )


def latch_housing(name, w=55.36, d=25.4, h=45.52, corner=6.35, rim=5.08, bevel=10.16, notch=4.57):
    hw, hh = w / 2, h / 2
    profile = s3d.poly(
        [
            (-hw, -hh + bevel),
            (-hw + bevel, -hh),
            (hw - bevel, -hh),
            (hw, -hh + bevel),
            (hw, hh),
            (bevel, hh),
            (0, hh - notch),
            (-bevel, hh),
            (-hw, hh),
        ],
        fillet=corner,
    )
    body = s3d.extrude(name, profile, d, both=True)
    body = round_rims(body, rim)
    return s3d.at(body, rx=90)


def round_rims(body, radius):
    return s3d.fillet(body, radius, edges="top bottom")
