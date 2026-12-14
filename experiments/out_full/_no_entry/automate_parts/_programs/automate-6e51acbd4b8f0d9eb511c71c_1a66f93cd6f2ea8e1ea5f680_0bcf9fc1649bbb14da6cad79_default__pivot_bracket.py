import math

import sand3d as s3d


def pivot_bracket_alone():
    b0 = pivot_bracket_body()
    return s3d.assembly("pivot_bracket_alone", b0)


def pivot_bracket_body():
    return s3d.group(
        "pivot_bracket_body",
        s3d.transform(pivot_bracket("pivot_bracket"), x=0, y=0, z=6.75, rx=0, ry=0, rz=0),
    )


def pivot_bracket(
    name,
    width=7.5,
    depth=6,
    height=13.5,
    thickness=2,
    corner=1.5,
    upright_bore=2.3,
    foot_bore=2.7,
    bevel=0.2,
):
    x_back = width / 2 - thickness
    foot_x = -width / 2 + depth / 2
    bottom = -height / 2
    top = height / 2
    outline = s3d.poly(
        [
            (-depth / 2, bottom),
            (depth / 2, bottom),
            (depth / 2, top - corner),
            s3d.arc(center=(depth / 2 - corner, top - corner), r=corner, start=0, end=90),
            (-depth / 2 + corner, top),
            s3d.arc(center=(-depth / 2 + corner, top - corner), r=corner, start=90, end=180),
        ]
    )
    plate = s3d.extrude(name, outline, thickness)
    plate = s3d.chamfer(plate, bevel, edges="top")
    plate = s3d.at(plate, rx=90, rz=90, x=x_back)
    foot_profile = s3d.poly(
        [
            (width / 2, -depth / 2),
            (width / 2, depth / 2),
            (foot_x, depth / 2),
            s3d.arc(center=(foot_x, 0), r=depth / 2, start=90, end=270),
        ]
    )
    foot = s3d.at(s3d.extrude("foot", foot_profile, thickness), z=bottom)
    plate = s3d.join(plate, foot)
    plate = mounting_bores(
        plate,
        upright_bore,
        foot_bore,
        width / 2,
        foot_x,
        top - thickness,
        bottom + thickness,
        bevel,
    )
    return plate


def mounting_bores(part, upright_d, foot_d, front, foot_x, pivot_z, base_top, bevel):
    part = s3d.hole(
        part,
        upright_d,
        on=s3d.Frame((front, 0, pivot_z), normal=(1, 0, 0)),
        csk=(upright_d + 2 * bevel, 90),
    )
    return s3d.hole(part, foot_d, on=s3d.Frame((foot_x, 0, base_top)))
