import math

import sand3d as s3d


def ring_gear_alone():
    b0 = ring_gear_body()
    return s3d.assembly("ring_gear_alone", b0)


def ring_gear_body():
    return s3d.group(
        "ring_gear_body",
        s3d.transform(ring_gear("ring_gear"), x=0, y=0, z=37.5, rx=0, ry=0, rz=0),
    )


def ring_gear(name, outer_d=75, width=5, teeth=30):
    root_d = outer_d - 12
    ring = s3d.extrude(name, s3d.circle(outer_d), width, both=True)
    s3d.hole(ring, root_d, depth=width)
    tooth = s3d.extrude("tooth", s3d.rect(6, 1.2), width, both=True)
    tooth = s3d.at(tooth, x=-1)
    copies = s3d.at(tooth, on=s3d.ring(teeth, root_d / 2 - 1))
    s3d.join(ring, copies)
    return s3d.at(ring, rx=90)
