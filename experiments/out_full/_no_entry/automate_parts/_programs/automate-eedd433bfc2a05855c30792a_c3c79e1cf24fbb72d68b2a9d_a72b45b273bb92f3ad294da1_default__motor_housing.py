import math

import sand3d as s3d


def motor_housing_alone():
    b0 = motor_housing_body()
    return s3d.assembly("motor_housing_alone", b0)


def motor_housing_body():
    return s3d.group(
        "motor_housing_body",
        s3d.transform(motor_housing("motor_housing"), x=0, y=0, z=22.1, rx=0, ry=0, rz=0),
    )


def motor_housing(
    name,
    length=57.8,
    body_d=41.27,
    flange_d=44.2,
    rear_d=34.92,
    rear_depth=10.16,
    front_d=28.45,
    front_depth=14.05,
    counter_d=33.02,
    counter_depth=4.83,
):
    half = length / 2
    body = turned_shell(name, half, body_d / 2, flange_d / 2)
    end_bores(body, half, rear_d, rear_depth, front_d, front_depth, counter_d, counter_depth)
    return body


def turned_shell(name, half, radius, flange_radius):
    profile = s3d.poly(
        [
            (0, -half),
            (radius, -half),
            (radius, 22.17),
            (21.59, 22.17),
            (flange_radius, 22.68),
            (flange_radius, 23.82),
            (21.845, 24.07),
            (20.315, 24.07),
            (20.315, 25.09),
            (20.57, 25.09),
            (21, 25.34),
            (21, 28.65),
            (20.855, half),
            (0, half),
        ]
    )
    return s3d.at(s3d.revolve(name, profile), ry=90)


def end_bores(body, half, rear_d, rear_depth, front_d, front_depth, counter_d, counter_depth):
    s3d.hole(body, rear_d, depth=rear_depth, on=s3d.Frame((-half, 0, 0), (-1, 0, 0)))
    s3d.hole(
        body,
        front_d,
        depth=front_depth,
        cbore=(counter_d, counter_depth),
        on=s3d.Frame((half, 0, 0), (1, 0, 0)),
    )
