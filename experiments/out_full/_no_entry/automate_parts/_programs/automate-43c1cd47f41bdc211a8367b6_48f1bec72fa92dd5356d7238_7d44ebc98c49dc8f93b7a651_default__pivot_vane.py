import math

import sand3d as s3d


def pivot_vane_alone():
    b0 = pivot_vane_body()
    return s3d.assembly("pivot_vane_alone", b0)


def pivot_vane_body():
    return s3d.group(
        "pivot_vane_body",
        s3d.transform(pivot_vane("pivot_vane"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def pivot_vane(name, thickness=5, length=33, height=10, shaft_d=6):
    shaft_y = -(length - shaft_d) / 2
    blade_length = length - shaft_d / 2
    vane = s3d.extrude(name, s3d.ellipse(height, blade_length), thickness, both=True)
    vane = s3d.at(vane, ry=90, y=shaft_d / 4)
    return add_pivot(vane, thickness, shaft_d, shaft_y)


def add_pivot(vane, thickness, diameter, y):
    pivot = s3d.extrude("pivot", s3d.circle(diameter), thickness, both=True)
    pivot = s3d.at(pivot, ry=90, y=y)
    return s3d.join(vane, pivot)
