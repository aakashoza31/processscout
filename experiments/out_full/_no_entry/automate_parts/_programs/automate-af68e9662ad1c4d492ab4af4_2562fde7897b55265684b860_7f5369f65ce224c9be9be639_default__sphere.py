import math

import sand3d as s3d


def sphere_alone():
    b0 = sphere_body()
    return s3d.assembly("sphere_alone", b0)


def sphere_body():
    return s3d.group(
        "sphere_body",
        s3d.transform(sphere("sphere"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def sphere(name, d=25.4):
    ball = s3d.at(s3d.sphere(name, d), z=-d / 2)
    return ball
