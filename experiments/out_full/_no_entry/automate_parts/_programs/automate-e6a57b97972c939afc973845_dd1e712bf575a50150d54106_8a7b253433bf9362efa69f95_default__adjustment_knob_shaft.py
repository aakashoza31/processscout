import math

import sand3d as s3d


def adjustment_knob_shaft_alone():
    b0 = adjustment_knob_shaft_body()
    return s3d.assembly("adjustment_knob_shaft_alone", b0)


def adjustment_knob_shaft_body():
    return s3d.group(
        "adjustment_knob_shaft_body",
        s3d.transform(
            adjustment_knob_shaft("adjustment_knob_shaft"), x=0, y=0, z=10, rx=0, ry=0, rz=0
        ),
    )


def adjustment_knob_shaft(name, collar_d=20, shaft_d=10, collar_len=9, shaft_len=27):
    collar = s3d.at(
        s3d.extrude("collar", s3d.circle(collar_d), collar_len, both=True), ry=90, x=13.5
    )
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_len, both=True), ry=90, x=-4.5)
    right_tip = s3d.at(s3d.cone("right_chamfer", collar_d, 1, d2=collar_d - 2), ry=90, x=18)
    left_tip = s3d.at(s3d.cone("left_chamfer", shaft_d, 1, d2=shaft_d - 2), ry=-90, x=-18)
    result = s3d.join(collar, shaft, right_tip, left_tip)
    return result
