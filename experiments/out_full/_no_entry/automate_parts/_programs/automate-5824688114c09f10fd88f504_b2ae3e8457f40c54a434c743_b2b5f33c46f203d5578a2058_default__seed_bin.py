import math

import sand3d as s3d


def seed_bin_alone():
    b0 = seed_bin_body()
    return s3d.assembly("seed_bin_alone", b0)


def seed_bin_body():
    return s3d.group(
        "seed_bin_body",
        s3d.transform(seed_bin("seed_bin"), x=0, y=0, z=20.04, rx=0, ry=0, rz=0),
    )


def seed_bin(
    name, d=70, h=40, wall=3, rim_h=12.5, inner_rim=10, foot_r=17.5, bowl_r=10, bowl_offset=3.5
):
    radius = d / 2
    bottom = -h / 2
    shoulder = h / 2 - rim_h
    foot_center = bottom + foot_r
    foot_offset = radius - (shoulder - foot_center) - foot_r * math.sqrt(2)
    inner_shoulder = h / 2 - inner_rim
    inner_center = inner_shoulder - (radius - wall) + bowl_offset + bowl_r * math.sqrt(2)
    outline = s3d.poly(
        [
            (0, bottom),
            (foot_offset, bottom),
            s3d.arc(center=(foot_offset, foot_center), r=foot_r, start=-90, end=-45),
            (radius, shoulder),
            (radius, h / 2),
            (0, h / 2),
        ]
    )
    bowl = s3d.revolve(name, outline)
    return funnel_cavity(
        bowl, radius - wall, h / 2, inner_shoulder, inner_center, bowl_r, bowl_offset
    )


def funnel_cavity(bowl, radius, top, shoulder, center, bottom_r, offset):
    diagonal = bottom_r / math.sqrt(2)
    profile = s3d.poly(
        [
            (0, top + 1),
            (radius, top + 1),
            (radius, shoulder),
            (offset + diagonal, center - diagonal),
            s3d.arc(center=(offset, center), r=bottom_r, start=-45, end=-90),
            (0, center - bottom_r),
        ]
    )
    void = s3d.revolve("cavity", profile)
    flat = radius - offset
    side = s3d.poly(
        [
            (-flat, top + 1),
            (flat, top + 1),
            (flat, shoulder),
            (diagonal, center - diagonal),
            s3d.arc(center=(0, center), r=bottom_r, start=-45, end=-135),
            (-flat, shoulder),
        ]
    )
    limiter = s3d.at(s3d.extrude("side_limit", side, radius * 2, both=True), rx=90)
    void = s3d.intersect(void, limiter)
    return s3d.cut(bowl, void)
