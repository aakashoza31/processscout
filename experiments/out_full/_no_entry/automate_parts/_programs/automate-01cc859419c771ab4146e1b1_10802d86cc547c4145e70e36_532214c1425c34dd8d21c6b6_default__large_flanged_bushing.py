import math

import sand3d as s3d


def large_flanged_bushing_alone():
    b0 = large_flanged_bushing_body()
    return s3d.assembly("large_flanged_bushing_alone", b0)


def large_flanged_bushing_body():
    return s3d.group(
        "large_flanged_bushing_body",
        s3d.transform(
            large_flanged_bushing("large_flanged_bushing"), x=0, y=0, z=2.54, rx=0, ry=0, rz=0
        ),
    )


def large_flanged_bushing(
    name,
    bore_d=6.59,
    flange_d=11.67,
    length=5.08,
    width=12.82,
    height=11.79,
    cx=-0.58,
    cy=0.06,
    lug_width=2.27,
    slope=0.18,
):
    radius = flange_d / 2
    bottom = -height / 2
    right = width / 2
    upper_y = cy + radius * slope / math.sqrt(1 + slope * slope)
    upper_x = cx + radius / math.sqrt(1 + slope * slope)
    inner_bottom = right - lug_width
    upper_inner = inner_bottom - slope * (upper_y - bottom)
    flange = s3d.at(s3d.extrude(name, s3d.circle(flange_d), length, both=True), x=cx, y=cy)
    flange = bore(flange, bore_d, cx, cy)
    lug = s3d.extrude(
        "lug",
        s3d.poly(
            [(inner_bottom, bottom), (right, bottom), (upper_x, upper_y), (upper_inner, upper_y)]
        ),
        length,
        both=True,
    )
    return s3d.join(flange, lug)


def bore(part, diameter, x, y):
    return s3d.hole(part, diameter, on=(x, y))
