import math

import sand3d as s3d


def guide_rail_alone():
    b0 = guide_rail_body()
    return s3d.assembly("guide_rail_alone", b0)


def guide_rail_body():
    return s3d.group(
        "guide_rail_body",
        s3d.transform(guide_rail("guide_rail"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def guide_rail(name, length=249.17, width=19.05, height=25.4):
    half_w = width / 2
    half_h = height / 2
    wall = width / 7.5
    floor = height * 0.27
    profile = s3d.poly(
        [
            (-half_h, -half_w),
            (half_h, -half_w),
            (half_h, half_w),
            (-half_h, half_w),
            (-half_h, half_w - wall),
            (half_h - floor, half_w - wall),
            (half_h - floor, -half_w + wall),
            (-half_h, -half_w + wall),
        ]
    )
    rail = s3d.extrude(name, profile, length, both=True)
    return s3d.at(rail, ry=90)
