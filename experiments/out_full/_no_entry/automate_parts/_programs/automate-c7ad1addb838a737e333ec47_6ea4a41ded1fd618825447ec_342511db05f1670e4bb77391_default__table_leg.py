import math

import sand3d as s3d


def table_leg_alone():
    b0 = table_leg_body()
    return s3d.assembly("table_leg_alone", b0)


def table_leg_body():
    return s3d.group(
        "table_leg_body",
        s3d.transform(table_leg("table_leg"), x=0, y=0, z=7.62, rx=0, ry=0, rz=0),
    )


def table_leg(
    name,
    width=32.36,
    thickness=1.88,
    height=15.24,
    ridge_half=0.94,
    ridge_z=-1.52,
    underside_z=-3.55,
    rail_slope=0.4,
    upright_outer=13.84,
    upright_width=2.03,
):
    x = width / 2
    z = height / 2
    inner_top = upright_outer - upright_width
    outer_cross = (
        upright_outer - rail_slope * (z - ridge_z) + rail_slope * rail_slope * ridge_half
    ) / (1 + rail_slope * rail_slope)
    inner_cross = (
        inner_top - rail_slope * (z - ridge_z) + rail_slope * rail_slope * ridge_half
    ) / (1 + rail_slope * rail_slope)
    outer_z = ridge_z - rail_slope * (outer_cross - ridge_half)
    inner_z = ridge_z - rail_slope * (inner_cross - ridge_half)
    foot_inner = ridge_half + (z + underside_z) / rail_slope
    half = s3d.extrude(
        name,
        s3d.poly(
            [
                (0, underside_z),
                (ridge_half, underside_z),
                (foot_inner, -z),
                (x, -z),
                (outer_cross, outer_z),
                (upright_outer, z),
                (inner_top, z),
                (inner_cross, inner_z),
                (ridge_half, ridge_z),
                (0, ridge_z),
            ]
        ),
        thickness,
        both=True,
    )
    image = s3d.transform(s3d.copy(half), mirror="x")
    leg = s3d.join(half, image)
    return s3d.at(leg, rx=90)
