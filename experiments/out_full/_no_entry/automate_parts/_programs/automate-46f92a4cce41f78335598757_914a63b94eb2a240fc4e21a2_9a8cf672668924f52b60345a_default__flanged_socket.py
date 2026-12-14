import math

import sand3d as s3d


def flanged_socket_alone():
    b0 = flanged_socket_body()
    return s3d.assembly("flanged_socket_alone", b0)


def flanged_socket_body():
    return s3d.group(
        "flanged_socket_body",
        s3d.transform(flanged_socket("flanged_socket"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def flanged_socket(name, flange_d=40, flange_h=3, neck_d=16, neck_h=8.5, bore_d=10.2):
    flange_r = flange_d / 2
    neck_r = neck_d / 2
    flange_bottom = -7.5
    flange_top = flange_bottom + flange_h
    neck_bottom = -2.5
    neck_top = neck_bottom + neck_h
    top = 7.5
    profile = [
        (0, flange_bottom),
        (flange_r, flange_bottom),
        (flange_r, flange_top),
        (flange_r - 2, neck_bottom),
        (neck_r, neck_bottom),
        (neck_r, neck_top),
        (neck_r - 1.5, top),
        (0, top),
    ]
    body = s3d.revolve(name, profile)
    upper_bore = s3d.extrude("upper bore", s3d.circle(bore_d), 13, both=True)
    upper_bore = s3d.at(upper_bore, z=1)
    lower_bore = s3d.extrude("lower bore", s3d.circle(4.1), 2, both=True)
    lower_bore = s3d.at(lower_bore, z=-6.5)
    s3d.cut(body, upper_bore, lower_bore)
    return body
