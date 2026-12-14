import math

import sand3d as s3d


def sheave_alone():
    b0 = sheave_body()
    return s3d.assembly("sheave_alone", b0)


def sheave_body():
    return s3d.group(
        "sheave_body",
        s3d.transform(sheave("sheave"), x=0, y=0, z=1078.89, rx=0, ry=0, rz=0),
    )


def sheave(name, width=1270, diameter=1778, bore_d=254, groove_r=152.4, rim_width=406.4):
    radius = diameter / 2
    shaft_r = bore_d
    hub_r = shaft_r + bore_d / 2
    shoulder = width / 2 - 2 * groove_r
    outline = s3d.poly(
        [
            (0, -width / 2),
            (shaft_r, -width / 2),
            (shaft_r, -shoulder),
            (hub_r, -shoulder),
            (hub_r, -rim_width / 2),
            (radius, -rim_width / 2),
            (radius, -groove_r),
            s3d.arc(center=(radius, 0), r=groove_r, start=270, end=90),
            (radius, rim_width / 2),
            (hub_r, rim_width / 2),
            (hub_r, shoulder),
            (shaft_r, shoulder),
            (shaft_r, width / 2),
            (0, width / 2),
        ]
    )
    wheel = s3d.revolve(name, outline)
    wheel = axial_bore(wheel, bore_d)
    return s3d.at(wheel, ry=90)


def axial_bore(wheel, diameter):
    return s3d.hole(wheel, diameter, on=wheel.face("top"))
