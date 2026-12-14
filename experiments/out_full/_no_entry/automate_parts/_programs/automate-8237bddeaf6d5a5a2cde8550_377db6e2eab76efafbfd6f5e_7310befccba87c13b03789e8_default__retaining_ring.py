import math

import sand3d as s3d


def retaining_ring_alone():
    b0 = retaining_ring_body()
    return s3d.assembly("retaining_ring_alone", b0)


def retaining_ring_body():
    return s3d.group(
        "retaining_ring_body",
        s3d.transform(retaining_ring("retaining_ring"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0),
    )


def retaining_ring(name, d=62.38, h=77.38, t=3):
    ring = s3d.extrude(name, s3d.circle(d), t, both=True)
    s3d.hole(ring, 51)
    ear_y = 35
    ear = s3d.at(s3d.extrude("ear", s3d.circle(7.4), t, both=True), y=ear_y)
    s3d.join(ring, ear, s3d.transform(s3d.copy(ear), mirror="y"))
    s3d.hole(ring, 5, on=s3d.grid(1, 2, 0, 2 * ear_y))
    return ring
