import math

import sand3d as s3d


def impeller_blade_alone():
    b0 = impeller_blade_body()
    return s3d.assembly("impeller_blade_alone", b0)


def impeller_blade_body():
    return s3d.group(
        "impeller_blade_body",
        s3d.transform(impeller_blade("impeller_blade"), x=0, y=0, z=64.64, rx=0, ry=0, rz=0),
    )


def impeller_blade(
    name,
    width=95.69,
    depth=151.88,
    height=129.29,
    shaft_d=12.7,
    shaft_len=118.11,
    foot_t=2.28,
    chord=50.8,
):
    sx = 34.79
    sy = 6.64
    bottom = -height / 2
    foot_w = 47.75
    foot_depth = depth / 2 + sy
    foot = s3d.at(
        s3d.extrude(name, s3d.rect(foot_w, foot_depth), foot_t),
        x=sx,
        y=sy - foot_depth / 2,
        z=bottom,
    )
    shaft_top = bottom + foot_t + shaft_len
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_len), x=sx, y=sy, z=bottom + foot_t)
    cap_h = 5.08
    cap = s3d.at(s3d.cylinder("cap", 11.53, cap_h), x=sx, y=sy, z=shaft_top)
    nib = s3d.at(
        s3d.extrude("drive", s3d.polygon(3, shaft_d / 2), height / 2 - shaft_top - cap_h),
        x=sx,
        y=sy,
        z=shaft_top + cap_h,
    )
    vane = blade_vane(chord, bottom + foot_t, 39.24, depth, width)
    return s3d.join(foot, shaft, cap, nib, vane)


def blade_vane(chord, bottom, top, depth, width):
    thickness = chord / 8
    profile = s3d.spline(
        [
            (-0.5 * chord, 0),
            (-0.46 * chord, -thickness * 0.8),
            (-0.35 * chord, -thickness),
            (0, -thickness * 0.5),
            (0.5 * chord, 0.05 * chord),
            (0, thickness * 0.5),
            (-0.35 * chord, thickness),
        ],
        closed=True,
    )
    span = top - bottom
    mid_x = -(width - chord) / 4
    return s3d.loft(
        "vane",
        s3d.at(profile, x=25, y=-50, z=bottom, rz=117),
        s3d.at(profile, x=17, y=-37, z=bottom + span / 6, rz=70),
        s3d.at(profile, x=mid_x, y=-11, z=bottom + span / 2, rz=30),
        s3d.at(profile, x=mid_x + 1, y=16, z=bottom + span * 0.7, rz=10),
        s3d.at(profile, x=14, y=depth / 2 - thickness, z=top, rz=0),
    )
