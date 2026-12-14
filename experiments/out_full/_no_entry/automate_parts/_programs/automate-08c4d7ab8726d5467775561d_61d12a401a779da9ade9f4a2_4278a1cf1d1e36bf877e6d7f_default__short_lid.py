import math

import sand3d as s3d


def short_lid_alone():
    b0 = short_lid_body()
    return s3d.assembly("short_lid_alone", b0)


def short_lid_body():
    return s3d.group(
        "short_lid_body",
        s3d.transform(short_lid("short_lid"), x=0, y=0, z=6.08, rx=0, ry=0, rz=0),
    )


def short_lid(
    name,
    d=26.8,
    bore_d=15.9,
    h=11.6,
    pitch=5.25,
    neck_d=22.2,
    spigot_d=23.6,
    groove_d=23.8,
    spigot_h=2.4,
    neck_h=0.8,
    groove_h=2.5,
    bevel=0.4,
):
    bottom = -h / 2 + 0.27
    shoulder = bottom + bevel + spigot_h + neck_h
    groove_bottom = shoulder + pitch - groove_h
    top = bottom + h
    profile = [
        (0, bottom),
        (spigot_d / 2 - bevel, bottom),
        (spigot_d / 2, bottom + bevel),
        (spigot_d / 2, shoulder - neck_h),
        (neck_d / 2, shoulder - neck_h),
        (neck_d / 2, shoulder),
        (d / 2, shoulder),
        (d / 2, groove_bottom),
        (groove_d / 2, groove_bottom),
        (groove_d / 2, groove_bottom + groove_h),
        (d / 2, groove_bottom + groove_h),
        (d / 2, top),
        (0, top),
    ]
    lid = s3d.revolve(name, profile)
    return axial_bore(lid, bore_d)


def axial_bore(lid, diameter):
    return s3d.hole(lid, diameter)
