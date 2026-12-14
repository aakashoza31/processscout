import math

import sand3d as s3d


def table_leg_alone():
    b0 = table_leg_body()
    return s3d.assembly("table_leg_alone", b0)


def table_leg_body():
    return s3d.group(
        "table_leg_body",
        s3d.transform(table_leg("table_leg"), x=0, y=0, z=438.58, rx=0, ry=0, rz=0),
    )


def table_leg(name, w=101.6, d=50.8, h=877.16):
    slope = d * 0.26 / 0.97
    profile = s3d.poly(
        [
            (0, -d / 2),
            (-slope, d / 2),
            (-(h - slope), d / 2),
            (-h, -d / 2),
        ]
    )
    leg = s3d.extrude(name, profile, w, both=True)
    leg = s3d.at(leg, ry=90, z=-h / 2)
    return leg
