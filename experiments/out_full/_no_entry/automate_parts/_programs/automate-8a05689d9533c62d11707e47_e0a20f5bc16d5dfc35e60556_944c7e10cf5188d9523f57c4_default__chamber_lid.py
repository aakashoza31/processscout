import math

import sand3d as s3d


def chamber_lid_alone():
    b0 = chamber_lid_body()
    return s3d.assembly("chamber_lid_alone", b0)


def chamber_lid_body():
    return s3d.group(
        "chamber_lid_body",
        s3d.transform(chamber_lid("chamber_lid"), x=0, y=0, z=6.39, rx=0, ry=0, rz=0),
    )


def chamber_lid(
    name,
    d=27,
    bore_d=15.5,
    h=11.6,
    neck_d=24,
    spigot_d=23.8,
    relief_d=22.2,
    flange_t=2.5,
    groove_h=2.5,
    lower_t=3,
    relief_h=0.8,
    bevel=0.4,
    pitch=1,
    datum=0.27,
):
    shoulder = h - flange_t - groove_h - lower_t
    root = spigot_d / 2 - bevel * 2
    crest = spigot_d / 2
    profile = [
        (0, 0),
        (crest - bevel, 0),
        (crest, bevel),
        (root, pitch / 2),
        (crest, pitch),
        (root, pitch * 1.5),
        (crest, pitch * 2),
        (root, pitch * 2.5),
        (crest, shoulder - relief_h),
        (relief_d / 2, shoulder - relief_h),
        (relief_d / 2, shoulder),
        (d / 2, shoulder),
        (d / 2, shoulder + lower_t),
        (neck_d / 2, shoulder + lower_t),
        (neck_d / 2, h - flange_t),
        (d / 2, h - flange_t),
        (d / 2, h),
        (0, h),
    ]
    lid = s3d.at(s3d.revolve(name, s3d.poly(profile)), z=datum - h / 2)
    return axial_bore(lid, bore_d)


def axial_bore(part, diameter):
    return s3d.hole(part, diameter, on=part.face("top"))
