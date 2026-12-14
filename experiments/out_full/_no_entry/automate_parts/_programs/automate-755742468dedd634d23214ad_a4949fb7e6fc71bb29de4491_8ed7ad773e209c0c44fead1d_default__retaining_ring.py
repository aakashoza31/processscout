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


def retaining_ring(
    name, outer_d=80, inner_d=61, thickness=3, cy=7.14, bore_offset=-0.46, opening_angle=100
):
    ring = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    ring = s3d.at(ring, y=cy)
    ring = bore(ring, inner_d, bore_offset, cy)
    ring = opening(ring, outer_d, thickness, cy, opening_angle)
    return ring


def bore(part, diameter, x, y):
    return s3d.hole(part, diameter, on=s3d.Frame((x, y, 0)))


def opening(part, diameter, thickness, cy, angle):
    reach = diameter
    spread = reach * math.tan(math.radians(angle / 2))
    profile = s3d.poly([(0, cy), (spread, cy + reach), (-spread, cy + reach)])
    tool = s3d.extrude("opening", profile, thickness * 2, both=True)
    return s3d.cut(part, tool)
