import math

import sand3d as s3d


def thick_chamber_lid_alone():
    b0 = thick_chamber_lid_body()
    return s3d.assembly("thick_chamber_lid_alone", b0)


def thick_chamber_lid_body():
    return s3d.group(
        "thick_chamber_lid_body",
        s3d.transform(thick_chamber_lid("thick_chamber_lid"), x=0, y=0, z=6.88, rx=0, ry=0, rz=0),
    )


def thick_chamber_lid(name, d=27, bore_d=15.5, h=13.1):
    r = d / 2
    ri = bore_d / 2
    z = h / 2
    foot = 22 / 2
    ring = 23.8 / 2
    neck = 22.2 / 2
    flange = 24 / 2
    profile = [
        (ri, -z),
        (foot, -z),
        (foot, -5.05),
        (ring, -5.05),
        (ring, -4.65),
        (neck, -4.65),
        (neck, -2.25),
        (12, -2.25),
        (12, -1.45),
        (r, -1.45),
        (r, 1.55),
        (12, 1.55),
        (12, 4.05),
        (r, 4.05),
        (r, z),
        (ri, z),
    ]
    return s3d.revolve(name, profile)
