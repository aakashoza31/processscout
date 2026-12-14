import math

import sand3d as s3d


def weight_ring_alone():
    b0 = weight_ring_body()
    return s3d.assembly("weight_ring_alone", b0)


def weight_ring_body():
    return s3d.group(
        "weight_ring_body",
        s3d.transform(weight_ring("weight_ring"), x=0, y=0, z=28.98, rx=0, ry=0, rz=0),
    )


def weight_ring(name, width=6, bore_d=52.8, outer_d=57.97):
    inner_r = bore_d / 2
    outer_r = outer_d / 2
    half_w = width / 2
    ring = s3d.revolve(name, [(outer_r, -half_w), (inner_r, half_w), (inner_r, -half_w)])
    return s3d.at(ring, ry=90)
