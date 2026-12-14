import math

import sand3d as s3d


def tommy_bar_alone():
    b0 = tommy_bar_body()
    return s3d.assembly("tommy_bar_alone", b0)


def tommy_bar_body():
    return s3d.group(
        "tommy_bar_body",
        s3d.transform(tommy_bar("tommy_bar"), x=0, y=0, z=41.25, rx=0, ry=0, rz=0),
    )


def tommy_bar(name, shaft_d=5, shaft_l=77.5, cap_d=10, cap_t=2.5):
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True)
    lower = s3d.at(s3d.extrude("lower_cap", s3d.circle(cap_d), cap_t, both=True), z=-40)
    upper = s3d.at(s3d.extrude("upper_cap", s3d.circle(cap_d), cap_t, both=True), z=40)
    return s3d.join(shaft, lower, upper)
