import math

import sand3d as s3d


def shaft_base_alone():
    b0 = shaft_base_body()
    return s3d.assembly("shaft_base_alone", b0)


def shaft_base_body():
    return s3d.group(
        "shaft_base_body",
        s3d.transform(shaft_base("shaft_base"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def shaft_base(name, width=40, depth=40, height=20, shaft_d=15, shaft_length=20, corner=5):
    base = s3d.extrude("base", s3d.rect(width, depth, chamfer=corner), height)
    base = s3d.at(base, z=-height)
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length)
    s3d.join(base, shaft)
    return base
