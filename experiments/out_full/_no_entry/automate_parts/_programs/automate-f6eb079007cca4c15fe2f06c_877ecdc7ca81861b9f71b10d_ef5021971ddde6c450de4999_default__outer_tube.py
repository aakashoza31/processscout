import math

import sand3d as s3d


def outer_tube_alone():
    b0 = outer_tube_body()
    return s3d.assembly("outer_tube_alone", b0)


def outer_tube_body():
    return s3d.group(
        "outer_tube_body",
        s3d.transform(outer_tube("outer_tube"), x=0, y=0, z=250, rx=0, ry=0, rz=0),
    )


def outer_tube(name, width=70, length=500, wall=1):
    outer = s3d.extrude(name, s3d.rect(width, width), length, both=True)
    inner = s3d.extrude("inside", s3d.rect(width - 2 * wall, width - 2 * wall), length, both=True)
    return s3d.cut(outer, inner)
