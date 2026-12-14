import math

import sand3d as s3d


def locating_pin_alone():
    b0 = locating_pin_body()
    return s3d.assembly("locating_pin_alone", b0)


def locating_pin_body():
    return s3d.group(
        "locating_pin_body",
        s3d.transform(locating_pin("locating_pin"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def locating_pin(name, length=25, shaft_d=5, tip_d=3):
    chamfer_l = (length - 23) / 2
    shaft_l = length - 2 * chamfer_l
    shaft = s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.at(shaft, ry=90)
    tip = s3d.cone("tip", shaft_d, chamfer_l, d2=tip_d)
    tip = s3d.at(tip, z=-chamfer_l / 2, ry=90, x=shaft_l / 2)
    other = s3d.transform(s3d.copy(tip), mirror="x")
    s3d.join(shaft, tip, other)
    return shaft
