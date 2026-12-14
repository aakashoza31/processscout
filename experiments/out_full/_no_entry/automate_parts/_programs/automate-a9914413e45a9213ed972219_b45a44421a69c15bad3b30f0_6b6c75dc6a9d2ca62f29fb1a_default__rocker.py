import math

import sand3d as s3d


def rocker_alone():
    b0 = rocker_body()
    return s3d.assembly("rocker_alone", b0)


def rocker_body():
    return s3d.group(
        "rocker_body",
        s3d.transform(rocker("rocker"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def rocker(name, width=250, depth=40, height=100, radius=128.125):
    center_z = -78.12
    body = s3d.at(s3d.cylinder("arc", 2 * radius, depth), rx=90, y=depth / 2, z=center_z)
    lower = s3d.at(
        s3d.extrude("lower", s3d.rect(width * 2, depth * 2), 2 * radius, both=True), z=-50 - radius
    )
    return s3d.cut(body, lower)
