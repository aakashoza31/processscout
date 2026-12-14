import math

import sand3d as s3d


def plunger_alone():
    b0 = plunger_body()
    return s3d.assembly("plunger_alone", b0)


def plunger_body():
    return s3d.group(
        "plunger_body",
        s3d.transform(plunger("plunger"), x=0, y=0, z=12, rx=0, ry=0, rz=0),
    )


def plunger(name, shaft_d=16, shaft_l=8, nose_d=12, nose_l=16):
    lower = s3d.at(s3d.cylinder("lower", shaft_d, shaft_l), z=-12)
    nose = s3d.at(s3d.cone("nose", nose_d, nose_l, d2=nose_d - 1), z=-4)
    return s3d.join(lower, nose)
