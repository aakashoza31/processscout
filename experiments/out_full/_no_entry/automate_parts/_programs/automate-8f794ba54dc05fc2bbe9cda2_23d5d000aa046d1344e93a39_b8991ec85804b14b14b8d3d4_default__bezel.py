import math

import sand3d as s3d


def bezel_alone():
    b0 = bezel_body()
    return s3d.assembly("bezel_alone", b0)


def bezel_body():
    return s3d.group(
        "bezel_body",
        s3d.transform(bezel("bezel"), x=0, y=0, z=3.75, rx=0, ry=0, rz=0),
    )


def bezel(name, outer=89.6, inner=79.5, thickness=7.5, hole_d=2, hole_radius=42.6):
    ring = s3d.extrude(name, s3d.circle(outer), thickness, both=True)
    s3d.hole(ring, inner, depth=thickness)
    s3d.hole(ring, hole_d, depth=thickness, on=s3d.ring(4, hole_radius, start=45))
    return ring
