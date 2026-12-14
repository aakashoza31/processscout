import math

import sand3d as s3d


def retaining_ring_alone():
    b0 = retaining_ring_body()
    return s3d.assembly("retaining_ring_alone", b0)


def retaining_ring_body():
    return s3d.group(
        "retaining_ring_body",
        s3d.transform(retaining_ring("retaining_ring"), x=0, y=0, z=6.01, rx=0, ry=0, rz=0),
    )


def retaining_ring(name, width=3.175, diameter=7.935):
    ring = s3d.torus(name, diameter, width)
    return s3d.at(ring, x=-width / 2, ry=90)
