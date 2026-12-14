import math

import sand3d as s3d


def worm_wheel_alone():
    b0 = worm_wheel_body()
    return s3d.assembly("worm_wheel_alone", b0)


def worm_wheel_body():
    return s3d.group(
        "worm_wheel_body",
        s3d.transform(worm_wheel("worm_wheel"), x=0, y=0, z=15.45, rx=0, ry=0, rz=0),
    )


def worm_wheel(
    name,
    width=11.13,
    diameter=25.4,
    bore_d=3.96,
    recess_d=20.62,
    hub_d=8.74,
    hub_length=8.74,
    ring_d=28.55,
    outer_r=3.17,
    inner_r=5.56,
):
    half = width / 2
    radius = diameter / 2
    ring_radius = ring_d / 2
    back = hub_length - half
    outer_angle = math.degrees(math.acos((radius - ring_radius) / outer_r))
    inner_angle = math.degrees(math.acos((recess_d / 2 - ring_radius) / inner_r))
    back_angle = 180 - math.degrees(math.asin(back / inner_r))
    inner_back = ring_radius - math.sqrt(inner_r**2 - back**2)
    outer_end = math.sqrt(outer_r**2 - (radius - ring_radius) ** 2)
    inner_end = math.sqrt(inner_r**2 - (recess_d / 2 - ring_radius) ** 2)
    profile = s3d.poly(
        [
            (bore_d / 2, -half),
            (hub_d / 2, -half),
            (hub_d / 2, back),
            (inner_back, back),
            s3d.arc(center=(ring_radius, 0), r=inner_r, start=back_angle, end=360 - inner_angle),
            (recess_d / 2, -half),
            (radius, -half),
            (radius, -outer_end),
            s3d.arc(center=(ring_radius, 0), r=outer_r, start=360 - outer_angle, end=outer_angle),
            (radius, half),
            (bore_d / 2, half),
        ]
    )
    return s3d.at(s3d.revolve(name, profile), ry=90)
