import math

import sand3d as s3d


def axle_bolt_alone():
    b0 = axle_bolt_body()
    return s3d.assembly("axle_bolt_alone", b0)


def axle_bolt_body():
    return s3d.group(
        "axle_bolt_body",
        s3d.transform(axle_bolt("axle_bolt"), x=0, y=0, z=10.32, rx=0, ry=0, rz=0),
    )


def axle_bolt(
    name, shaft_d=10, shaft_l=29, head_d=19.99, head_l=7, pitch=1.25, tip_d=8, tip_l=1, axis_z=0.13
):
    shoulder = (head_l - shaft_l - tip_l) / 2
    head = s3d.extrude(name, s3d.polygon(6, head_d), head_l, both=True)
    head = s3d.at(head, rz=90)
    head = s3d.transform(head, ry=90, x=shoulder - head_l / 2, z=axis_z)
    shaft = s3d.thread("thread", shaft_d, shaft_l, pitch)
    shaft = s3d.at(shaft, ry=90, x=shoulder, z=axis_z)
    tip = s3d.cone("tip", shaft_d, tip_l, d2=tip_d)
    tip = s3d.at(tip, ry=90, x=shoulder + shaft_l, z=axis_z)
    return s3d.join(head, shaft, tip)
