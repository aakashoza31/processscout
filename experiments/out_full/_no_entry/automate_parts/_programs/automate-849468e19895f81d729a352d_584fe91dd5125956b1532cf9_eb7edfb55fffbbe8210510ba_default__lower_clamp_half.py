import math

import sand3d as s3d


def lower_clamp_half_alone():
    b0 = lower_clamp_half_body()
    return s3d.assembly("lower_clamp_half_alone", b0)


def lower_clamp_half_body():
    return s3d.group(
        "lower_clamp_half_body",
        s3d.transform(lower_clamp_half("lower_clamp_half"), x=0, y=0, z=31.15, rx=0, ry=0, rz=0),
    )


def lower_clamp_half(
    name, outer_d=115, width=15, inner_d=53, ring_d=100, channel_d=9, center_z=31.09
):
    body = radial_band(name, inner_d / 2, outer_d / 2, width)
    lobe = radial_round("lobe", ring_d / 2, width / 2, width)
    twin = s3d.transform(s3d.copy(lobe), mirror="z")
    body = s3d.join(body, lobe, twin)
    groove = radial_round("channel", ring_d / 2, width / 2, channel_d)
    image = s3d.transform(s3d.copy(groove), mirror="z")
    body = s3d.cut(body, groove, image)
    return s3d.at(body, rx=-90, z=center_z)


def radial_band(name, inner_r, outer_r, width):
    profile = s3d.poly(
        [(inner_r, -width / 2), (outer_r, -width / 2), (outer_r, width / 2), (inner_r, width / 2)]
    )
    return s3d.revolve(name, profile, angle=180)


def radial_round(name, radius, offset, diameter):
    profile = s3d.poly([s3d.arc(center=(radius, offset), r=diameter / 2, start=0, end=360)])
    return s3d.revolve(name, profile, angle=180)
