import math

import sand3d as s3d


def inner_tube_alone():
    b0 = inner_tube_body()
    return s3d.assembly("inner_tube_alone", b0)


def inner_tube_body():
    return s3d.group(
        "inner_tube_body",
        s3d.transform(inner_tube("inner_tube"), x=0, y=0, z=300, rx=0, ry=0, rz=0),
    )


def inner_tube(name, width=60, length=600, wall=4):
    outer = s3d.extrude(name, s3d.rect(width, width), length, both=True)
    inner = s3d.extrude("bore", s3d.rect(width - 2 * wall, width - 2 * wall), length + 2, both=True)
    return s3d.cut(outer, inner)
