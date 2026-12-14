import math

import sand3d as s3d


def angle_bracket_alone():
    b0 = angle_bracket_body()
    return s3d.assembly("angle_bracket_alone", b0)


def angle_bracket_body():
    return s3d.group(
        "angle_bracket_body",
        s3d.transform(angle_bracket("angle_bracket"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def angle_bracket(name, width=20, depth=30, height=30, hole_d=10):
    t = 2
    base = s3d.at(s3d.extrude(name, s3d.rect(width, depth), t, both=True), z=-14)
    wall = s3d.at(s3d.extrude("wall", s3d.rect(width, t), height - t, both=True), y=14, z=1)
    s3d.join(base, wall)
    s3d.hole(base, hole_d, on=s3d.Frame((0, -5, -15)))
    s3d.hole(base, hole_d, on=s3d.Frame((0, 15, 5), normal=(0, -1, 0)))
    return base
