import math

import sand3d as s3d


def yo_yo_half_alone():
    b0 = yo_yo_half_body()
    return s3d.assembly("yo_yo_half_alone", b0)


def yo_yo_half_body():
    return s3d.group(
        "yo_yo_half_body",
        s3d.transform(yo_yo_half("yo_yo_half"), x=0, y=0, z=5.08, rx=0, ry=0, rz=0),
    )


def yo_yo_half(name, diameter=50.8, height=10.16, bore_d=2.54, hub_d=7.62, recess_d=40.64):
    radius = recess_d / 2
    rim_r = height / 2
    wall = height / 4
    inner_top = diameter / 2 - wall * (1 + math.sqrt(2))
    diagonal = inner_top + wall
    delta = diagonal - radius
    inner_x = (delta + math.sqrt(2 * wall * wall - delta * delta)) / 2
    inner_z = delta - inner_x
    angle = math.degrees(math.atan2(inner_z, inner_x))
    outline = s3d.poly(
        [
            (0, -wall),
            (hub_d / 2, -wall),
            (hub_d / 2, wall),
            (inner_top, wall),
            (radius + inner_x, inner_z),
            s3d.arc(center=(radius, 0), r=wall, start=angle, end=-90),
            (radius, -rim_r),
            s3d.arc(center=(radius, 0), r=rim_r, start=-90, end=0),
            (radius, rim_r),
            (0, rim_r),
        ]
    )
    body = s3d.revolve(name, outline)
    return hub_bore(body, bore_d, rim_r)


def hub_bore(body, diameter, depth):
    return s3d.hole(body, diameter, depth=depth, on=body.face("top"))
