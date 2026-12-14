import math

import sand3d as s3d


def tabletop_alone():
    b0 = tabletop_body()
    return s3d.assembly("tabletop_alone", b0)


def tabletop_body():
    return s3d.group(
        "tabletop_body",
        s3d.transform(tabletop("tabletop"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def tabletop(name, w=500, d=300, t=25, bore_d=10, inset=10):
    top = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    left = s3d.Frame((-w / 2 + inset, 0, 0), normal=(0, 1, 0))
    right = s3d.Frame((w / 2 - inset, 0, 0), normal=(0, 1, 0))
    s3d.hole(top, bore_d, on=[left, right])
    return top
