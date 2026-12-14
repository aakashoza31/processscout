import math

import sand3d as s3d


def pivot_spool_alone():
    b0 = pivot_spool_body()
    return s3d.assembly("pivot_spool_alone", b0)


def pivot_spool_body():
    return s3d.group(
        "pivot_spool_body",
        s3d.transform(pivot_spool("pivot_spool"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def pivot_spool(name, diameter=140, height=100, shaft_d=100):
    flange_h = height / 4
    inner_d = diameter * 0.87
    waist_h = height / 2
    waist = s3d.extrude(name, s3d.circle(shaft_d), waist_h, both=True)
    lower = s3d.at(s3d.cone("lower flange", inner_d, flange_h, d2=diameter), z=-height / 2)
    upper = s3d.at(
        s3d.cone("upper flange", diameter, flange_h, d2=inner_d), z=height / 2 - flange_h
    )
    return s3d.join(waist, lower, upper)
