import math

import sand3d as s3d


def pivot_pin_alone():
    b0 = pivot_pin_body()
    return s3d.assembly("pivot_pin_alone", b0)


def pivot_pin_body():
    return s3d.group(
        "pivot_pin_body",
        s3d.transform(pivot_pin("pivot_pin"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def pivot_pin(name, shaft_d=4, flange_d=8, length=2):
    lower = s3d.at(s3d.cylinder("lower", flange_d, length), z=-2)
    upper = s3d.at(s3d.cylinder("upper", shaft_d, length), z=0)
    s3d.join(lower, upper)
    return lower
