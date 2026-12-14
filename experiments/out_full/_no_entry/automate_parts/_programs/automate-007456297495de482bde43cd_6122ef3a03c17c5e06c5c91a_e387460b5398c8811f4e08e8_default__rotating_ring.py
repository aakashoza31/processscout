import math

import sand3d as s3d


def rotating_ring_alone():
    b0 = rotating_ring_body()
    return s3d.assembly("rotating_ring_alone", b0)


def rotating_ring_body():
    return s3d.group(
        "rotating_ring_body",
        s3d.transform(rotating_ring("rotating_ring"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def rotating_ring(
    name, outer_d=125.65, inner_d=93.88, thickness=5, hole_d=3.5, pitch=109.73, hole_length=15.92
):
    ring = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    s3d.hole(ring, inner_d, depth=thickness)
    cross_holes(ring, hole_d, pitch, hole_length)
    return ring


def cross_holes(ob, d, pitch, length):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.local(ob, ry=90))
    s3d.hole(ob, d, on=frames, depth=length)
