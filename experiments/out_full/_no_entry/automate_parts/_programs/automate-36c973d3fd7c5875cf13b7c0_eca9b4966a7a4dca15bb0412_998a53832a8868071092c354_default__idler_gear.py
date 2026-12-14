import math

import sand3d as s3d


def idler_gear_alone():
    b0 = idler_gear_body()
    return s3d.assembly("idler_gear_alone", b0)


def idler_gear_body():
    return s3d.group(
        "idler_gear_body",
        s3d.transform(idler_gear("idler_gear"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def idler_gear(
    name, diameter=25, thickness=8, hub_d=12.6, bore_d=2, teeth=10, shoulder_r=3, edge_r=0.4
):
    hub = s3d.extrude(name, s3d.circle(hub_d), thickness, both=True)
    add_teeth(hub, diameter / 2, hub_d / 2, thickness, teeth, shoulder_r, edge_r)
    s3d.hole(hub, bore_d)
    return hub


def add_teeth(hub, radius, root, thickness, count, shoulder, rounding):
    half = thickness / 2
    profile = s3d.poly(
        [
            (root - rounding, -half),
            (radius - shoulder, -half),
            s3d.arc(center=(radius - shoulder, -half + shoulder), r=shoulder, start=270, end=360),
            (radius, half - shoulder),
            s3d.arc(center=(radius - shoulder, half - shoulder), r=shoulder, start=0, end=90),
            (root - rounding, half),
        ]
    )
    tooth = s3d.revolve("tooth", profile, angle=180 / count)
    tooth = s3d.at(tooth, rz=-180 / count)
    s3d.join(hub, s3d.at(tooth, on=s3d.ring(count, 0)))
