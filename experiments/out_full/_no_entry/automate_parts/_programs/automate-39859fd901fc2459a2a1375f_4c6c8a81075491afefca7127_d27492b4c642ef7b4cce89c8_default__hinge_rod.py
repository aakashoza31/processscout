import math

import sand3d as s3d


def hinge_rod_alone():
    b0 = hinge_rod_body()
    return s3d.assembly("hinge_rod_alone", b0)


def hinge_rod_body():
    return s3d.group(
        "hinge_rod_body",
        s3d.transform(hinge_rod("hinge_rod"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0),
    )


def hinge_rod(name, length=1185, diameter=3, rib_d=0.1):
    core = s3d.at(s3d.extrude("core", s3d.circle(diameter), length, both=True), ry=90)
    rib = s3d.at(s3d.extrude("rib", s3d.circle(rib_d), length, both=True), ry=90, y=diameter / 2)
    twin = s3d.transform(s3d.copy(rib), mirror="y")
    s3d.join(core, rib, twin)
    return s3d.at(core, z=diameter / 2)
