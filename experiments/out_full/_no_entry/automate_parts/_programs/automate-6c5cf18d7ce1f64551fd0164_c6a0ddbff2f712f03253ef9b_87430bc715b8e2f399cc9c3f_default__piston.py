import math

import sand3d as s3d


def piston_alone():
    b0 = piston_body()
    return s3d.assembly("piston_alone", b0)


def piston_body():
    return s3d.group(
        "piston_body",
        s3d.transform(piston("piston"), x=0, y=0, z=32.5, rx=0, ry=0, rz=0),
    )


def piston(name, d=89.02, bore_d=81.02, h=65, bore_h=60):
    wall_h = h - 5
    wall = s3d.at(s3d.extrude(name + "_wall", s3d.circle(d), wall_h, both=True), z=-2.5)
    cap = s3d.at(s3d.extrude(name + "_cap", s3d.circle(88.71), 5, both=True), z=30)
    s3d.join(wall, cap)
    s3d.hole(wall, bore_d, depth=bore_h, on=s3d.bbox(wall, "-Z"))
    return wall
