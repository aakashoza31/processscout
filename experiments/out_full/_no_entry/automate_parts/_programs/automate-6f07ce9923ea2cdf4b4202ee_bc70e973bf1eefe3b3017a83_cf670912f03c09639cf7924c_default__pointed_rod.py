import math

import sand3d as s3d


def pointed_rod_alone():
    b0 = pointed_rod_body()
    return s3d.assembly("pointed_rod_alone", b0)


def pointed_rod_body():
    return s3d.group(
        "pointed_rod_body",
        s3d.transform(pointed_rod("pointed_rod"), x=0, y=0, z=72.5, rx=0, ry=0, rz=0),
    )


def pointed_rod(name, length=145, shaft_d=5, across=7):
    shank_len = length - 10
    shank = s3d.at(s3d.extrude("shank", s3d.polygon(6, across), shank_len, both=True), z=-5)
    shoulder = s3d.at(s3d.cone("shoulder", shaft_d, 5, d2=2), z=62.5)
    point = s3d.at(s3d.cone("point", 1.5, 5, d2=0.5), z=67.5)
    rod = s3d.join(shank, shoulder, point)
    return rod
