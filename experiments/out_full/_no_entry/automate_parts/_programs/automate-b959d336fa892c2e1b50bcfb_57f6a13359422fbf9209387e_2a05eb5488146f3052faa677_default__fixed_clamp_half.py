import math

import sand3d as s3d


def fixed_clamp_half_alone():
    b0 = fixed_clamp_half_body()
    return s3d.assembly("fixed_clamp_half_alone", b0)


def fixed_clamp_half_body():
    return s3d.group(
        "fixed_clamp_half_body",
        s3d.transform(fixed_clamp_half("fixed_clamp_half"), x=0, y=0, z=12.76, rx=0, ry=0, rz=0),
    )


def fixed_clamp_half(
    name, width=62.91, depth=48.09, height=25.51, bore_d=37, pin_d=7, gap=6.5, lug_d=18.4, rim=0.965
):
    cx = -0.33
    cy = -4.81
    lug_x = -23.37
    lug_y = -17.32
    lug_r = 6.68
    profile = s3d.poly(
        [
            (-31, -13),
            s3d.spline([(-31, -13), (-28, -6), (-22, 7), (-12, 16), (0, 20.5), (7, 19), (11, 16)]),
            (28.5, depth / 2),
            (width / 2, 10),
            (13.84, 7.08),
            s3d.arc(center=(cx, cy), r=bore_d / 2, start=40, end=190),
            (lug_x + lug_r, lug_y),
            s3d.arc(center=(lug_x, lug_y), r=lug_r, start=0, end=-180),
            (-31, -13),
        ]
    )
    body = s3d.extrude(name, profile, height - 0.51, both=True)
    s3d.hole(body, pin_d, on=(-23.5, -18.03))
    body = pivot_relief(body, lug_d, height - 0.51, 7.7, width)
    body = jaw_slot(body, width, gap)
    s3d.soften(body, rim)
    return body


def pivot_relief(body, diameter, height, web, width):
    x = -23.5
    y = -15.03
    relief = s3d.poly(
        [
            (-width, -width),
            (-width, y),
            (x - diameter / 2, y),
            s3d.arc(center=(x, y), r=diameter / 2, start=180, end=0),
            (0, y),
            (0, -width),
        ]
    )
    tool = s3d.at(s3d.extrude("pivot relief", relief, (height - web) / 2), z=web / 2)
    twin = s3d.transform(s3d.copy(tool), mirror="z")
    return s3d.cut(body, tool, twin)


def jaw_slot(body, width, gap):
    tool = s3d.at(s3d.extrude("jaw slot", s3d.rect(width, width), gap, both=True), x=width / 2 + 12)
    return s3d.cut(body, tool)
