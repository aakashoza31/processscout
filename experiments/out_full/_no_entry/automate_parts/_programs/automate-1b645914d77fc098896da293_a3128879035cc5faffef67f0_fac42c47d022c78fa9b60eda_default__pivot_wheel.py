import math

import sand3d as s3d


def pivot_wheel_alone():
    b0 = pivot_wheel_body()
    return s3d.assembly("pivot_wheel_alone", b0)


def pivot_wheel_body():
    return s3d.group(
        "pivot_wheel_body",
        s3d.transform(pivot_wheel("pivot_wheel"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def pivot_wheel(name, diameter=101.6, width=50.8, hub_d=25.4, flange_t=3.175):
    wheel_depth = width / 2
    outer_r = diameter / 2
    core_r = (diameter - hub_d) / 2
    hub_r = hub_d / 2
    outline = s3d.poly(
        [
            (0, -wheel_depth),
            (hub_r, -wheel_depth),
            (hub_r, 0),
            (outer_r, 0),
            (outer_r, flange_t),
            (core_r, flange_t),
            (core_r, wheel_depth - flange_t),
            (outer_r, wheel_depth - flange_t),
            (outer_r, wheel_depth),
            (0, wheel_depth),
        ]
    )
    wheel = s3d.revolve(name, outline)
    return s3d.at(wheel, rx=90)
