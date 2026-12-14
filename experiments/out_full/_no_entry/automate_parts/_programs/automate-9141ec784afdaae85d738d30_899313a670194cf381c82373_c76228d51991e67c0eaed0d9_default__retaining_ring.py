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


def retaining_ring(name, outer_d=50, bore_d=46, thickness=3, width=55, ear_w=3):
    ring = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    s3d.hole(ring, bore_d)
    ears = s3d.at(
        s3d.extrude("ear", s3d.rect((width - outer_d) / 2 + 1, ear_w), thickness, both=True),
        x=outer_d / 2 + ((width - outer_d) / 2 - 1) / 2,
    )
    other = s3d.transform(s3d.copy(ears), mirror="x")
    s3d.join(ring, ears, other)
    return ring
