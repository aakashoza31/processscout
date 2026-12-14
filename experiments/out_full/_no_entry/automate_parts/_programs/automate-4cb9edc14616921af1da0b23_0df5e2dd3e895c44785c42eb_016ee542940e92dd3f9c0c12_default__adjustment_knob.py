import math

import sand3d as s3d


def adjustment_knob_alone():
    b0 = adjustment_knob_body()
    return s3d.assembly("adjustment_knob_alone", b0)


def adjustment_knob_body():
    return s3d.group(
        "adjustment_knob_body",
        s3d.transform(adjustment_knob("adjustment_knob"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def adjustment_knob(name, w=52.57, d=50, h=35):
    return s3d.extrude(name, s3d.polygon(10, w), h, both=True)
