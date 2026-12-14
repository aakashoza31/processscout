import math

import sand3d as s3d


def hydrating_ring_alone():
    b0 = hydrating_ring_body()
    return s3d.assembly("hydrating_ring_alone", b0)


def hydrating_ring_body():
    return s3d.group(
        "hydrating_ring_body",
        s3d.transform(hydrating_ring("hydrating_ring"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def hydrating_ring(name, outer_d=22, upper_bore=20, lower_bore=15.5, height=2):
    profile = [
        (lower_bore / 2, -height / 2),
        (outer_d / 2, -height / 2),
        (outer_d / 2, height / 2),
        (upper_bore / 2, height / 2),
        (upper_bore / 2, 0),
        (17 / 2, 0),
        (17 / 2, height / 4),
        (lower_bore / 2, height / 4),
    ]
    return s3d.revolve(name, profile)
