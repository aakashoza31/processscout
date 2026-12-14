import math

import sand3d as s3d


def piston_rod_alone():
    b0 = piston_rod_body()
    return s3d.assembly("piston_rod_alone", b0)


def piston_rod_body():
    return s3d.group(
        "piston_rod_body",
        s3d.transform(piston_rod("piston_rod"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def piston_rod(name, flange_d=25.4, flange_l=6.35, rod_d=19.05, rod_l=94.46, tip_d=17.46):
    flange = s3d.at(s3d.cylinder("flange", flange_d, flange_l), z=-50.8)
    rod = s3d.at(s3d.cylinder("rod", rod_d, rod_l), z=-44.45)
    tip = s3d.at(s3d.cone("tip", rod_d, (tip_d and (rod_d - tip_d) / 2), d2=tip_d), z=49.61)
    s3d.join(flange, rod, tip)
    return flange
