import math

import sand3d as s3d


def oring_alone():
    b0 = oring_body()
    return s3d.assembly("oring_alone", b0)


def oring_body():
    return s3d.group(
        "oring_body",
        s3d.transform(oring("oring"), x=0, y=0, z=1.2, rx=0, ry=0, rz=0),
    )


def oring(name, ring_diameter=20.2, section=2.4):
    ring = s3d.torus(name, ring_diameter, section)
    return s3d.at(ring, z=-section / 2)
