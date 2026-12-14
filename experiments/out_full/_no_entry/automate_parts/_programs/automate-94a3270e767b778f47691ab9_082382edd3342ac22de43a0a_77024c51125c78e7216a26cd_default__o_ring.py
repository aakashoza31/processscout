import math

import sand3d as s3d


def o_ring_alone():
    b0 = o_ring_body()
    return s3d.assembly("o_ring_alone", b0)


def o_ring_body():
    return s3d.group(
        "o_ring_body",
        s3d.transform(o_ring("o_ring"), x=0, y=0, z=16.59, rx=0, ry=0, rz=0),
    )


def o_ring(name, tube_d=5.33, centerline_d=25.32):
    ring = s3d.torus(name, centerline_d, tube_d)
    ring = s3d.at(ring, z=-(centerline_d / 2 + tube_d))
    ring = s3d.at(ring, ry=90)
    return s3d.at(ring, x=-tube_d / 2, z=0)
