import math

import sand3d as s3d


def end_cap_alone():
    b0 = end_cap_body()
    return s3d.assembly("end_cap_alone", b0)


def end_cap_body():
    return s3d.group(
        "end_cap_body",
        s3d.transform(end_cap("end_cap"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def end_cap(name, diameter=12.7, overall_length=26.1):
    radius = diameter / 2
    shaft_length = overall_length - radius
    tip_center = -overall_length / 2 + radius
    shaft = s3d.at(
        s3d.extrude(name, s3d.circle(diameter), shaft_length, both=True), y=radius / 2, rx=90
    )
    ball = s3d.at(s3d.sphere("round_tip", diameter), y=tip_center, z=-radius)
    return s3d.join(shaft, ball)
