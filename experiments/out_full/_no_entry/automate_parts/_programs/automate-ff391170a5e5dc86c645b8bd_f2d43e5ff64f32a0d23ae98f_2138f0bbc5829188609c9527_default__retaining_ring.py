import math

import sand3d as s3d


def retaining_ring_alone():
    b0 = retaining_ring_body()
    return s3d.assembly("retaining_ring_alone", b0)


def retaining_ring_body():
    return s3d.group(
        "retaining_ring_body",
        s3d.transform(retaining_ring("retaining_ring"), x=0, y=0, z=51.5, rx=0, ry=0, rz=0),
    )


def retaining_ring(name, outer_d=103, bore_d=82, width=7.7):
    r = outer_d / 2
    b = bore_d / 2
    profile = [
        (b + 4, -width / 2),
        (r - 5.5, -width / 2),
        (r - 5.5, -0.15),
        (r - 0.5, 0.35),
        (r, 0.35),
        (r, width / 2),
        (b + 1, width / 2),
        (b, 2.85),
        (b, 0.15),
        (b + 4, -0.15),
    ]
    shape = s3d.revolve(name, profile)
    return s3d.at(shape, rx=-90)
