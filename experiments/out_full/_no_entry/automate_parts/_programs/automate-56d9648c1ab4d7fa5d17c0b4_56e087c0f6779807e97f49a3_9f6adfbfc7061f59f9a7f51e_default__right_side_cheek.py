import math

import sand3d as s3d


def right_side_cheek_alone():
    b0 = right_side_cheek_body()
    return s3d.assembly("right_side_cheek_alone", b0)


def right_side_cheek_body():
    return s3d.group(
        "right_side_cheek_body",
        s3d.transform(right_side_cheek("right_side_cheek"), x=0, y=0, z=54.98, rx=0, ry=0, rz=0),
    )


def right_side_cheek(name, w=153.23, d=85.73, h=109.95, tilt=21.2):
    a = math.radians(tilt)
    c, s = math.cos(a), math.sin(a)
    length = (w * c - h * s) / (c * c - s * s)
    thickness = (h * c - w * s) / (c * c - s * s)
    profile = s3d.poly([(-length / 2, -d / 2), (length / 2, -d / 2), (-length / 2, d / 2)])
    ob = s3d.extrude(name, profile, thickness, both=True)
    return s3d.at(ob, ry=tilt)
