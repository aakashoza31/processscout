import math

import sand3d as s3d


def perforated_ring_alone():
    b0 = perforated_ring_body()
    return s3d.assembly("perforated_ring_alone", b0)


def perforated_ring_body():
    return s3d.group(
        "perforated_ring_body",
        s3d.transform(perforated_ring("perforated_ring"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def perforated_ring(name, diameter=304.8, thickness=3.18, hole_d=3.2, pitch_radius=105):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, hole_d, on=s3d.ring(50, pitch_radius))
    return plate
