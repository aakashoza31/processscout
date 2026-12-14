import math

import sand3d as s3d


def radial_bearing_alone():
    b0 = radial_bearing_body()
    return s3d.assembly("radial_bearing_alone", b0)


def radial_bearing_body():
    return s3d.group(
        "radial_bearing_body",
        s3d.transform(radial_bearing("radial_bearing"), x=0, y=0, z=15.46, rx=0, ry=0, rz=0),
    )


def radial_bearing(name, width=7.94, diameter=28.58, bore=12.7):
    half = width / 2
    outer = diameter / 2
    inner = bore / 2
    lip = outer - 1.0
    face_inner = inner + 0.9
    recess = half - 0.2
    profile = [
        (inner, -half),
        (outer - 0.7, -half),
        (outer - 0.25, -half + 0.3),
        (outer, -half + 0.65),
        (outer, half - 0.65),
        (outer - 0.25, half - 0.3),
        (outer - 0.7, half),
        (lip, half),
        (lip - 0.25, recess),
        (face_inner + 0.4, recess),
        (face_inner, half),
        (inner + 0.35, half),
        (inner, half - 0.35),
        (inner, -half + 0.35),
        (inner + 0.35, -half),
        (face_inner, -half),
        (face_inner + 0.4, -recess),
        (lip - 0.25, -recess),
        (lip, -half),
    ]
    bearing = s3d.revolve(name, profile)
    return s3d.at(bearing, ry=90)
