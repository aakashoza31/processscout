import math

import sand3d as s3d


def pencil_barrel_alone():
    b0 = pencil_barrel_body()
    return s3d.assembly("pencil_barrel_alone", b0)


def pencil_barrel_body():
    return s3d.group(
        "pencil_barrel_body",
        s3d.transform(pencil_barrel("pencil_barrel"), x=0, y=0, z=39.63, rx=0, ry=0, rz=0),
    )


def pencil_barrel(name, diameter=10.2, length=79.26, bore=8.5):
    barrel = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.hole(barrel, bore)
    return barrel
