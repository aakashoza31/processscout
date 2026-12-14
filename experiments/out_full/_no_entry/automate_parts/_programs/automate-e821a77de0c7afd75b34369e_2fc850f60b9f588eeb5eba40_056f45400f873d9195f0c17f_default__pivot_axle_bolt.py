import math

import sand3d as s3d


def pivot_axle_bolt_alone():
    b0 = pivot_axle_bolt_body()
    return s3d.assembly("pivot_axle_bolt_alone", b0)


def pivot_axle_bolt_body():
    return s3d.group(
        "pivot_axle_bolt_body",
        s3d.transform(pivot_axle_bolt("pivot_axle_bolt"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def pivot_axle_bolt(name, length=13, diameter=8, bore_d=4.46, end_diameter=7.58):
    shaft = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.chamfer(shaft, (diameter - end_diameter) / 2, edges="top bottom", angle=45)
    shaft = s3d.transform(shaft, ry=90)
    return cross_bore(shaft, bore_d)


def cross_bore(shaft, diameter):
    return s3d.hole(shaft, diameter, on=s3d.bbox(shaft, "+Y"))
