import math

import sand3d as s3d


def upper_clamp_half_alone():
    b0 = upper_clamp_half_body()
    return s3d.assembly("upper_clamp_half_alone", b0)


def upper_clamp_half_body():
    return s3d.group(
        "upper_clamp_half_body",
        s3d.transform(upper_clamp_half("upper_clamp_half"), x=0, y=0, z=31.15, rx=0, ry=0, rz=0),
    )


def upper_clamp_half(
    name, outer_d=115, width=15, bore_d=9, inner_d=54, bead_radius=50, base_z=-31.09
):
    half = width / 2
    bead_r = outer_d / 2 - bead_radius
    profile = s3d.poly(
        [
            (inner_d / 2, -half),
            (bead_radius - bead_r, -half),
            s3d.arc((bead_radius, -half), bead_r, 180, 360),
            (outer_d / 2, half),
            s3d.arc((bead_radius, half), bead_r, 0, 180),
            (inner_d / 2, half),
        ]
    )
    body = s3d.revolve(name, profile, angle=180)
    body = rim_channels(body, bead_radius, half, bore_d)
    return s3d.at(body, rx=90, z=base_z)


def rim_channels(body, radius, axial, diameter):
    profile = s3d.poly([s3d.arc((radius, axial), diameter / 2, 0, 360)])
    channel = s3d.revolve("rim_channel", profile, angle=180)
    other = s3d.transform(s3d.copy(channel), mirror="z")
    return s3d.cut(body, channel, other)
