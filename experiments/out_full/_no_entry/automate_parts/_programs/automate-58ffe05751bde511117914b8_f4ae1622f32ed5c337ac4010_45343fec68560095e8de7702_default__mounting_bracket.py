import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=12.6, rx=0, ry=0, rz=0),
    )


def mounting_bracket(name, width=18.65, depth=22.7, height=25.2):
    t = 2
    wall = 1.5
    base = s3d.at(s3d.extrude(name, s3d.rect(width, depth), t, both=True), z=-height / 2 + t / 2)
    wall_h = height - t
    side = s3d.extrude("wall", s3d.rect(width, wall), wall_h, both=True)
    side = s3d.at(side, z=-height / 2 + t + wall_h / 2, y=depth / 2 - wall / 2)
    other = s3d.transform(s3d.copy(side), mirror="y")
    s3d.join(base, side, other)
    add_holes(base, depth)
    return base


def add_holes(ob, depth):
    p = depth / 2
    s3d.hole(ob, 3.8, depth=3, on=s3d.Frame((5.02, p, 10.1), normal=(0, -1, 0)))
    s3d.hole(ob, 3.8, depth=3, on=s3d.Frame((5.02, p, -7.9), normal=(0, -1, 0)))
    s3d.hole(ob, 4.5, depth=3, on=s3d.Frame((5.02, -p, 10.1), normal=(0, 1, 0)))
    s3d.hole(ob, 4.5, depth=3, on=s3d.Frame((5.02, -p, -7.9), normal=(0, 1, 0)))
    s3d.hole(ob, 4.9, depth=3, on=s3d.Frame((-4.38, p, 1.1), normal=(0, -1, 0)))
