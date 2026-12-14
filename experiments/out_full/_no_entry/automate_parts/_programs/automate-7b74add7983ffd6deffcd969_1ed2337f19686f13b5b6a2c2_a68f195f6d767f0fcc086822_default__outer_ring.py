import math

import sand3d as s3d


def outer_ring_alone():
    b0 = outer_ring_body()
    return s3d.assembly("outer_ring_alone", b0)


def outer_ring_body():
    return s3d.group(
        "outer_ring_body",
        s3d.transform(outer_ring("outer_ring"), x=0, y=0, z=6.05, rx=0, ry=0, rz=0),
    )


def outer_ring(name, outer_d=194.1, height=12.1, inner_d=170):
    ring = s3d.at(s3d.tube("outer_rail", outer_d, outer_d - 3, height), y=2.06, z=-height / 2)
    inner = s3d.at(s3d.tube("inner_rail", inner_d + 4, inner_d, height), y=2.06, z=-height / 2)
    s3d.join(ring, inner)
    web = s3d.extrude("diagonal_web", s3d.rect(15, 1.2), height, both=True)
    webs = s3d.at(web, on=s3d.ring(44, 90.8).move(y=2.06))
    s3d.join(ring, webs)
    ear = s3d.extrude("mounting_ear", s3d.rect(28, 12), 4, both=True)
    ear = s3d.at(ear, y=-101, z=-4)
    twin = s3d.transform(s3d.copy(ear), mirror="y")
    s3d.join(ring, ear, twin)
    s3d.hole(ring, 5, on=s3d.Frame((0, -102.44, -2), normal=(1, 0, 0)), depth=40)
    return ring
