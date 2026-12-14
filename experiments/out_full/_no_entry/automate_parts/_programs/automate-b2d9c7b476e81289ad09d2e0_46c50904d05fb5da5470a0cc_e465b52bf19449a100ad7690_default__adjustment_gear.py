import math

import sand3d as s3d


def adjustment_gear_alone():
    b0 = adjustment_gear_body()
    return s3d.assembly("adjustment_gear_alone", b0)


def adjustment_gear_body():
    return s3d.group(
        "adjustment_gear_body",
        s3d.transform(adjustment_gear("adjustment_gear"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def adjustment_gear(
    name, thickness=5, diameter=8, disk_length=3, scallop_d=1.6, pin_d=3, root_radius=1, scallops=6
):
    shoulder = -thickness / 2 + disk_length
    tip = thickness / 2
    radius = pin_d / 2
    profile = s3d.poly(
        [
            (0, -thickness / 2),
            (diameter / 2, -thickness / 2),
            (diameter / 2, shoulder),
            (radius + root_radius, shoulder),
            s3d.arc(
                center=(radius + root_radius, shoulder + root_radius),
                r=root_radius,
                start=270,
                end=180,
            ),
            (radius, tip),
            (0, tip),
        ]
    )
    wheel = s3d.revolve(name, profile)
    wheel = scalloped_rim(wheel, scallop_d, diameter / 2, scallops)
    return s3d.at(wheel, ry=90)


def scalloped_rim(wheel, diameter, radius, count):
    return s3d.hole(wheel, diameter, on=s3d.ring(count, radius, start=180 / count))
