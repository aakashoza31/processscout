import math

import sand3d as s3d


def seal_ring_alone():
    b0 = seal_ring_body()
    return s3d.assembly("seal_ring_alone", b0)


def seal_ring_body():
    return s3d.group(
        "seal_ring_body",
        s3d.transform(seal_ring("seal_ring"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def seal_ring(
    name,
    outer_d=89.6,
    bore_d=70,
    thickness=8,
    lower_bore_d=80,
    fillet_r=5,
    shoulder_z=1.1,
    hole_d=1.6,
    hole_radius=42.6,
    hole_depth=5.4,
):
    bottom = -thickness / 2
    top = thickness / 2
    radius = outer_d / 2
    tangent_z = top - fillet_r
    profile = s3d.poly(
        [
            (lower_bore_d / 2, bottom),
            (radius, bottom),
            (radius, tangent_z),
            s3d.arc(center=(radius - fillet_r, tangent_z), r=fillet_r, start=0, end=90),
            (bore_d / 2, top),
            (bore_d / 2, shoulder_z),
            (lower_bore_d / 2, shoulder_z),
        ]
    )
    part = s3d.revolve(name, profile)
    drill_pattern(part, hole_d, hole_radius, hole_depth)
    return part


def drill_pattern(part, diameter, radius, depth):
    return s3d.hole(
        part, diameter, depth=depth, on=s3d.ring(4, radius, start=45, on=s3d.bbox(part, "-Z"))
    )
