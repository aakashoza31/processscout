import math

import sand3d as s3d


def bayonet_socket_alone():
    b0 = bayonet_socket_body()
    return s3d.assembly("bayonet_socket_alone", b0)


def bayonet_socket_body():
    return s3d.group(
        "bayonet_socket_body",
        s3d.transform(bayonet_socket("bayonet_socket"), x=0, y=0, z=22.5, rx=0, ry=0, rz=0),
    )


def bayonet_socket(
    name,
    body_d=72.6,
    bore_d=52,
    body_h=38,
    collar_d=63.5,
    collar_h=7,
    ear_d=89.6,
    ear_h=5.26,
    ear_angle=40,
    axis_y=-4.25,
):
    height = body_h + collar_h
    bottom = -height / 2
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_h), y=axis_y, z=bottom)
    collar = s3d.at(
        s3d.extrude("collar", s3d.circle(collar_d), collar_h), y=axis_y, z=bottom + body_h
    )
    body = s3d.join(body, collar)
    body = add_ears(body, collar_d, ear_d, ear_h, ear_angle, bottom, axis_y)
    return axial_bore(body, bore_d, axis_y)


def add_ears(body, root_d, ear_d, ear_h, ear_angle, bottom, axis_y):
    profile = s3d.poly([(root_d / 2, 0), (ear_d / 2, 0), (ear_d / 2, ear_h), (root_d / 2, ear_h)])
    ear = s3d.revolve("bayonet_ear", profile, angle=ear_angle)
    ears = s3d.at(
        ear, on=s3d.ring(3, 0, start=90 - ear_angle / 2, on=s3d.Frame((0, axis_y, bottom)))
    )
    return s3d.join(body, ears)


def axial_bore(body, bore_d, axis_y):
    return s3d.hole(body, bore_d, on=s3d.Frame((0, axis_y, 0)))
