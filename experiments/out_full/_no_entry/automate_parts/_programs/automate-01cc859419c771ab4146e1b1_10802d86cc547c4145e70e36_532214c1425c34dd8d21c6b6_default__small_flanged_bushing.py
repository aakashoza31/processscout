import math

import sand3d as s3d


def small_flanged_bushing_alone():
    b0 = small_flanged_bushing_body()
    return s3d.assembly("small_flanged_bushing_alone", b0)


def small_flanged_bushing_body():
    return s3d.group(
        "small_flanged_bushing_body",
        s3d.transform(
            small_flanged_bushing("small_flanged_bushing"), x=0, y=0, z=2.54, rx=0, ry=0, rz=0
        ),
    )


def small_flanged_bushing(
    name,
    width=13.19,
    height=12.58,
    outer_d=12.1,
    bore_d=7.02,
    thickness=5.08,
    arc_sweep=320,
    inner_angle=5,
):
    radius = outer_d / 2
    cx = radius - width / 2
    cy = height / 2 - radius
    angle = math.radians(arc_sweep)
    end_x = cx + radius * math.cos(angle)
    end_y = cy + radius * math.sin(angle)
    bottom = -height / 2
    inner_x = end_x + (end_y - bottom) * math.tan(math.radians(inner_angle))
    outline = s3d.poly(
        [
            (cx + radius, cy),
            s3d.arc(center=(cx, cy), r=radius, start=0, end=arc_sweep),
            (inner_x, bottom),
            (width / 2, bottom),
        ]
    )
    body = s3d.extrude(name, outline, thickness, both=True)
    return bushing_bore(body, bore_d, cx, cy)


def bushing_bore(body, diameter, cx, cy):
    return s3d.hole(body, diameter, on=s3d.Frame((cx, cy, 0)))
