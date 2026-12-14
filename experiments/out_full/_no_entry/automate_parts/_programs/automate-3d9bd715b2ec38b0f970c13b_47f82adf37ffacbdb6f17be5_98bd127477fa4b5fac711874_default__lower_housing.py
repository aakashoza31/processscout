import math

import sand3d as s3d


def lower_housing_alone():
    b0 = lower_housing_body()
    return s3d.assembly("lower_housing_alone", b0)


def lower_housing_body():
    return s3d.group(
        "lower_housing_body",
        s3d.transform(lower_housing("lower_housing"), x=0, y=0, z=57.61, rx=0, ry=0, rz=0),
    )


def lower_housing(
    name,
    w=40.64,
    d=20.32,
    h=115.22,
    axis_y=11.97,
    flange=39.37,
    floor_y=-3.27,
    slot_w=1.78,
    slot_pitch=8.13,
    neck=20.32,
    barrel_bottom=-10.62,
    barrel_top=27.5,
    crown=49.99,
):
    lower = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, -h / 2),
                (19.05, -h / 2),
                s3d.spline(
                    [
                        (15, -53),
                        (11, -46),
                        (neck / 2, -39),
                        (neck / 2, -29),
                        (12, -22),
                        (16, -16),
                        (flange / 2, -13.16),
                    ]
                ),
                (flange / 2, barrel_bottom),
                (0, barrel_bottom),
            ]
        ),
    )
    upper = s3d.revolve(
        "shoulder",
        s3d.poly(
            [
                (0, barrel_top),
                (flange / 2, barrel_top),
                s3d.spline([(18, 28), (15.5, 30), (14, 34), (12.4, 38), (11.7, 40)]),
                s3d.spline([(10.16, 41), (10.16, 42), (11.5, 43.78)]),
                (14.31, 43.78),
                (14.31, 45.56),
                (11.67, 47.96),
                (9.335, crown),
                (0, crown),
            ]
        ),
    )
    barrel = s3d.at(
        s3d.extrude("barrel", s3d.polygon(8, flange), barrel_top - barrel_bottom), z=barrel_bottom
    )
    body = s3d.join(lower, barrel, upper)
    body = s3d.at(body, y=axis_y)
    trim = s3d.at(s3d.box("half_cut", w * 2, d * 2, h * 2), y=axis_y + d, z=-h)
    s3d.cut(body, trim)
    add_slots(
        body,
        slot_w,
        slot_pitch,
        axis_y - floor_y,
        barrel_top - barrel_bottom,
        barrel_bottom,
        (floor_y + axis_y) / 2,
    )
    tab = s3d.at(s3d.box("tab", 6.24, 3.81, h / 2 - crown), x=5.2, y=axis_y - 3.81 / 2, z=crown)
    s3d.join(body, tab, s3d.transform(s3d.copy(tab), mirror="x"))
    return body


def add_slots(body, width, pitch, depth, height, z, y):
    tool = s3d.extrude("slot", s3d.rect(width, depth), height)
    s3d.cut(body, s3d.at(tool, on=s3d.grid(3, 1, pitch), z=z, y=y))
