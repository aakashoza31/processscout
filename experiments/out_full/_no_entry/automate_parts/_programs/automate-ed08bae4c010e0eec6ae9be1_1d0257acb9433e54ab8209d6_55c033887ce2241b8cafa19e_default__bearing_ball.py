import math

import sand3d as s3d


def bearing_ball_alone():
    b0 = bearing_ball_body()
    return s3d.assembly("bearing_ball_alone", b0)


def bearing_ball_body():
    return s3d.group(
        "bearing_ball_body",
        s3d.transform(bearing_ball("bearing_ball"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def bearing_ball(name, d=8):
    return s3d.at(s3d.sphere(name, d), z=-d / 2)
