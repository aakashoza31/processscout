import math

import sand3d as s3d


def pointed_tip_alone():
    b0 = pointed_tip_body()
    return s3d.assembly("pointed_tip_alone", b0)


def pointed_tip_body():
    return s3d.group(
        "pointed_tip_body",
        s3d.transform(pointed_tip("pointed_tip"), x=0, y=0, z=5.91, rx=0, ry=0, rz=0),
    )


def pointed_tip(name, length=12.7, diameter=11.81, tip_diameter=1.65):
    shaft_length = length * 0.6
    cone_length = length - shaft_length
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(diameter), shaft_length, both=True),
        ry=90,
        x=-length / 2 + shaft_length / 2,
    )
    point = s3d.at(
        s3d.cone("point", diameter, cone_length, d2=tip_diameter),
        ry=90,
        x=-length / 2 + shaft_length,
    )
    return s3d.join(shaft, point)
