import math

import sand3d as s3d


def nose_cone_alone():
    b0 = nose_cone_body()
    return s3d.assembly("nose_cone_alone", b0)


def nose_cone_body():
    return s3d.group(
        "nose_cone_body",
        s3d.transform(nose_cone("nose_cone"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def nose_cone(
    name, d=41, shaft_d=39, shaft_h=30, lower_d=19, cone_h=10, tip_h=60, bore_d=5, bore_z=-25.55
):
    height = cone_h + shaft_h + tip_h
    bottom = -height / 2
    shoulder = bottom + cone_h + shaft_h
    part = s3d.at(s3d.cylinder(name, shaft_d, shaft_h), z=bottom + cone_h)
    heel = s3d.at(s3d.cone("heel", lower_d, cone_h, d2=shaft_d), z=bottom)
    tip = s3d.at(s3d.cone("tip", d, tip_h), z=shoulder)
    part = s3d.join(part, heel, tip)
    return cross_bore(part, bore_d, bore_z)


def cross_bore(part, diameter, height):
    return s3d.hole(part, diameter, on=s3d.Frame((0, 0, height), normal=(0, 1, 0)))
