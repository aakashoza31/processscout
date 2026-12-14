import math

import sand3d as s3d


def handle_alone():
    b0 = handle_body()
    return s3d.assembly("handle_alone", b0)


def handle_body():
    return s3d.group(
        "handle_body",
        s3d.transform(handle("handle"), x=0, y=0, z=400, rx=0, ry=0, rz=0),
    )


def handle(name, w=25, d=25, length=800):
    wall = (w - 21) / 2
    outer = s3d.extrude("outer", s3d.rect(w, d), length, both=True)
    inner = s3d.extrude("inner", s3d.rect(w - 2 * wall, d - 2 * wall), length + 2, both=True)
    tube = s3d.cut(outer, inner)
    return tube
