import math

import sand3d as s3d


def funnel_alone():
    b0 = funnel_body()
    return s3d.assembly("funnel_alone", b0)


def funnel_body():
    return s3d.group(
        "funnel_body",
        s3d.transform(funnel("funnel"), x=0, y=0, z=39.37, rx=0, ry=0, rz=0),
    )


def funnel(
    name,
    h=78.74,
    mouth_d=69.85,
    outlet_d=25.4,
    outer_outlet_d=31.75,
    lip_d=76.2,
    lip_r=2.54,
    half_angle=16.26,
):
    bottom = -h / 2 + lip_r
    top = h / 2
    lip_radius = lip_d / 2
    profile = s3d.poly(
        [
            (mouth_d / 2, bottom),
            (lip_radius - lip_r, bottom),
            s3d.arc(center=(lip_radius, bottom), r=lip_r, start=180, end=450 + half_angle),
            (outer_outlet_d / 2, top),
            (outlet_d / 2, top),
        ]
    )
    return s3d.revolve(name, profile)
