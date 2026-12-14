import math

import sand3d as s3d


def retaining_ring_alone():
    b0 = retaining_ring_body()
    return s3d.assembly("retaining_ring_alone", b0)


def retaining_ring_body():
    return s3d.group(
        "retaining_ring_body",
        s3d.transform(retaining_ring("retaining_ring"), x=0, y=0, z=3.08, rx=0, ry=0, rz=0),
    )


def retaining_ring(
    name, outer_d=25.4, inner_top_d=19.05, inner_bottom_d=22.23, height=6.15, angle=14.48
):
    # The CAD faces describe two opposing cones meeting at a narrow radial section.
    # A meridian section makes the annular wedge; centering it on the box in z.
    half = height / 2
    outer_r = outer_d / 2
    inner_top_r = inner_top_d / 2
    inner_bottom_r = inner_bottom_d / 2
    profile = [(inner_top_r, half), (outer_r, half), (inner_bottom_r, -half)]
    return s3d.revolve(name, profile)
