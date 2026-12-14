import math

import sand3d as s3d


def stepped_plunger_alone():
    b0 = stepped_plunger_body()
    return s3d.assembly("stepped_plunger_alone", b0)


def stepped_plunger_body():
    return s3d.group(
        "stepped_plunger_body",
        s3d.transform(stepped_plunger("stepped_plunger"), x=0, y=0, z=62.7, rx=0, ry=0, rz=0),
    )


def stepped_plunger(
    name, lower_d=126, lower_l=55, middle_d=147, middle_l=46.6, upper_d=171.7, upper_l=23.8
):
    overlap = lower_l / 1000
    lower = s3d.at(s3d.cylinder("lower", lower_d, lower_l + overlap), z=-62.7)
    middle = s3d.at(s3d.cylinder("middle", middle_d, middle_l + overlap), z=-7.7 - overlap)
    upper = s3d.at(s3d.cylinder("upper", upper_d, upper_l), z=38.9 - overlap)
    return s3d.join(lower, middle, upper)
