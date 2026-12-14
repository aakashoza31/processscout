import math

import sand3d as s3d


def spindle_housing_alone():
    b0 = spindle_housing_body()
    return s3d.assembly("spindle_housing_alone", b0)


def spindle_housing_body():
    return s3d.group(
        "spindle_housing_body",
        s3d.transform(spindle_housing("spindle_housing"), x=0, y=0, z=33, rx=0, ry=0, rz=0),
    )


def spindle_housing(
    name,
    outer_d=82,
    height=66,
    hub_d=44,
    bore_d=26.9,
    round_r=3,
    lower_floor=-13.8,
    upper_floor=-1.8,
    lower_angle=5.95,
    inner_angle=3.6,
    outer_angle=3.29,
):
    r = outer_d / 2
    bottom = -height / 2
    top = height / 2
    hub_top = top - round_r
    # Fillet-circle radii specified on the turned section.
    lower_lip = 75.41 / 2
    upper_lip = 75.67 / 2
    lower_hub = 53.41 / 2
    upper_hub = 53.63 / 2
    lower_rim = 60.59 / 2
    upper_rim = 60.33 / 2
    outline = s3d.poly(
        [
            (r, bottom + round_r),
            (r, top - round_r),
            s3d.arc(center=(r - round_r, top - round_r), r=round_r, start=0, end=90),
            (upper_lip, top),
            s3d.arc(center=(upper_lip, top - round_r), r=round_r, start=90, end=180 - outer_angle),
            tangent_point(upper_rim, upper_floor + round_r, round_r, -outer_angle),
            s3d.arc(
                center=(upper_rim, upper_floor + round_r), r=round_r, start=-outer_angle, end=-90
            ),
            (upper_hub, upper_floor),
            s3d.arc(
                center=(upper_hub, upper_floor + round_r),
                r=round_r,
                start=270,
                end=180 + inner_angle,
            ),
            (hub_d / 2, hub_top),
            (bore_d / 2, hub_top),
            (bore_d / 2, bottom),
            (hub_d / 2, bottom),
            tangent_point(lower_hub, lower_floor - round_r, round_r, 180 - lower_angle),
            s3d.arc(
                center=(lower_hub, lower_floor - round_r),
                r=round_r,
                start=180 - lower_angle,
                end=90,
            ),
            (lower_rim, lower_floor),
            s3d.arc(
                center=(lower_rim, lower_floor - round_r), r=round_r, start=90, end=lower_angle
            ),
            tangent_point(lower_lip, bottom + round_r, round_r, 180 + lower_angle),
            s3d.arc(
                center=(lower_lip, bottom + round_r), r=round_r, start=180 + lower_angle, end=270
            ),
            (r - round_r, bottom),
            s3d.arc(center=(r - round_r, bottom + round_r), r=round_r, start=270, end=360),
        ]
    )
    return s3d.revolve(name, outline)


def tangent_point(radius, height, fillet_r, angle):
    return (
        radius + fillet_r * math.cos(math.radians(angle)),
        height + fillet_r * math.sin(math.radians(angle)),
    )
