import math

import sand3d as s3d


def tapered_foot_alone():
    b0 = tapered_foot_body()
    return s3d.assembly("tapered_foot_alone", b0)


def tapered_foot_body():
    return s3d.group(
        "tapered_foot_body",
        s3d.transform(tapered_foot("tapered_foot"), x=0, y=0, z=2.35, rx=0, ry=0, rz=0),
    )


def tapered_foot(name, height=4.7, foot_d=6, neck_d=3.2, foot_h=1, neck_h=1.2, socket_w=2.2):
    cone_h = height - foot_h - neck_h
    bottom_z = -height / 2
    foot = s3d.at(s3d.cylinder(name, foot_d, foot_h), z=bottom_z)
    taper = s3d.at(s3d.cone("taper", foot_d, cone_h, d2=neck_d), z=bottom_z + foot_h)
    neck = s3d.at(s3d.cylinder("neck", neck_d, neck_h), z=height / 2 - neck_h)
    foot = s3d.join(foot, taper, neck)
    return square_socket(foot, socket_w, cone_h)


def square_socket(ob, width, depth):
    return s3d.pocket(ob, s3d.rect(width, width), depth=depth, on=ob.face("bottom"))
