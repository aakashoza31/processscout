import math

import sand3d as s3d


def oring_alone():
    b0 = oring_body()
    return s3d.assembly("oring_alone", b0)


def oring_body():
    return s3d.group(
        "oring_body",
        s3d.transform(oring("oring"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def oring(name, major_d=38.1, cord=3.175):
    ring = s3d.torus(name, major_d, cord)
    ring = s3d.at(ring, z=-cord / 2)
    return ring
