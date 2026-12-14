import math

import sand3d as s3d


def ball_alone():
    b0 = ball_body()
    return s3d.assembly("ball_alone", b0)


def ball_body():
    return s3d.group(
        "ball_body",
        s3d.transform(ball("ball"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def ball(name, d=30, bore_d=2, bore_length=25.07, offset_x=6, offset_z=7.02):
    ob = s3d.at(s3d.sphere(name, d), z=-d / 2)
    drill_bores(ob, bore_d, bore_length, offset_x, offset_z)
    return ob


def drill_bores(ob, d, length, x, z):
    tool = s3d.at(s3d.extrude("bore", s3d.circle(d), length, both=True), rx=90)
    s3d.cut(ob, s3d.at(s3d.copy(tool), x=x, z=z), s3d.at(s3d.copy(tool), x=-x, z=z))
