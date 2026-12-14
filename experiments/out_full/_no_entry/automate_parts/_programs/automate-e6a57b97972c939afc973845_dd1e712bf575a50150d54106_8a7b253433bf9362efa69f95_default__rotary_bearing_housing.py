import math

import sand3d as s3d


def rotary_bearing_housing_alone():
    b0 = rotary_bearing_housing_body()
    return s3d.assembly("rotary_bearing_housing_alone", b0)


def rotary_bearing_housing_body():
    return s3d.group(
        "rotary_bearing_housing_body",
        s3d.transform(
            rotary_bearing_housing("rotary_bearing_housing"), x=0, y=0, z=20, rx=0, ry=0, rz=0
        ),
    )


def rotary_bearing_housing(
    name,
    d=60,
    h=40,
    bore_d=22,
    shaft_d=36,
    hole_d=6,
    flange_h=30,
    bevel=2,
    drill_depth=12.15,
    drill_angle=118,
):
    low = -h / 2
    shoulder = low + h - flange_h
    high = h / 2
    profile = s3d.poly(
        [
            (0, low),
            (shaft_d / 2 - bevel, low),
            (shaft_d / 2, low + bevel),
            (shaft_d / 2, shoulder),
            (d / 2 - bevel, shoulder),
            (d / 2, shoulder + bevel),
            (d / 2, high - bevel),
            (d / 2 - bevel, high),
            (0, high),
        ]
    )
    body = s3d.revolve(name, profile)
    s3d.hole(body, bore_d)
    radial_drilling(body, d / 2, (shoulder + high) / 2, hole_d, drill_depth, drill_angle)
    return body


def radial_drilling(body, radius, z, diameter, depth, angle):
    frames = s3d.ring(4, radius, on=s3d.Frame((0, 0, z))).turn(ry=90)
    s3d.hole(body, diameter, on=frames, depth=depth)
    point_h = diameter / 2 / math.tan(math.radians(angle / 2))
    point = s3d.cone("drill_point", diameter, point_h)
    point = s3d.at(point, on=frames, z=-depth, ry=180)
    s3d.cut(body, point)
