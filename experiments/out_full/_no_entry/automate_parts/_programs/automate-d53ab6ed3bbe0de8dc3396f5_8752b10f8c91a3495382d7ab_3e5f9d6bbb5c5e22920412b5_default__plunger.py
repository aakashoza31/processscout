import math

import sand3d as s3d


def plunger_alone():
    b0 = plunger_body()
    return s3d.assembly("plunger_alone", b0)


def plunger_body():
    return s3d.group(
        "plunger_body",
        s3d.transform(plunger("plunger"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def plunger(
    name, flange_d=25.4, flange_h=6.35, shaft_d=19.05, shaft_h=94.46, tip_d=17.46, tip_h=0.635
):
    flange = s3d.at(s3d.cylinder("flange", flange_d, flange_h), z=-50.8)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_h), z=-44.45)
    tip = s3d.at(s3d.cone("tip", shaft_d, tip_h, d2=tip_d), z=50.165)
    s3d.join(flange, shaft, tip)
    return flange
