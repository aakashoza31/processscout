import math

import sand3d as s3d


def square_tube_alone():
    b0 = square_tube_body()
    return s3d.assembly("square_tube_alone", b0)


def square_tube_body():
    return s3d.group(
        "square_tube_body",
        s3d.transform(square_tube("square_tube"), x=0, y=0, z=350, rx=0, ry=0, rz=0),
    )


def square_tube(name, w=40, length=700, wall=2):
    outer = s3d.extrude(name, s3d.rect(w, w), length, both=True)
    inner_width = w - 2 * wall
    bore = s3d.extrude("inner", s3d.rect(inner_width, inner_width), length + 2, both=True)
    return s3d.cut(outer, bore)
