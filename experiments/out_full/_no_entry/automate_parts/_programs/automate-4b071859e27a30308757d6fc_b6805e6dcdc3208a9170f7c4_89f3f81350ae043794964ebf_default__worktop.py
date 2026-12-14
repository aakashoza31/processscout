import math

import sand3d as s3d


def worktop_alone():
    b0 = worktop_body()
    return s3d.assembly("worktop_alone", b0)


def worktop_body():
    return s3d.group(
        "worktop_body",
        s3d.transform(worktop("worktop"), x=0, y=0, z=11, rx=0, ry=0, rz=0),
    )


def worktop(name, w=1500, d=650, t=22):
    slab = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    return slab
