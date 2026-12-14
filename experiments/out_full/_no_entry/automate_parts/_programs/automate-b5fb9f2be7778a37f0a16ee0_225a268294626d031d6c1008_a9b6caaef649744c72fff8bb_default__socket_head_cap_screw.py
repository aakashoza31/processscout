import math

import sand3d as s3d


def socket_head_cap_screw_alone():
    b0 = socket_head_cap_screw_body()
    return s3d.assembly("socket_head_cap_screw_alone", b0)


def socket_head_cap_screw_body():
    return s3d.group(
        "socket_head_cap_screw_body",
        s3d.transform(
            socket_head_cap_screw("socket_head_cap_screw"), x=0, y=0, z=7.04, rx=0, ry=0, rz=0
        ),
    )


def socket_head_cap_screw(name, length=48, shaft_d=8, head_d=13, head_l=7.2):
    tip_l = 0.8
    shaft_l = length - head_l - tip_l
    shaft = s3d.at(
        s3d.extrude("shank", s3d.circle(shaft_d), shaft_l, both=True),
        x=-length / 2 + head_l + shaft_l / 2,
        ry=90,
    )
    head = s3d.at(
        s3d.extrude("head", s3d.circle(head_d), head_l, both=True),
        x=-length / 2 + head_l / 2,
        ry=90,
    )
    tip = s3d.at(s3d.cone("tip", shaft_d, tip_l, d2=shaft_d - 1.6), x=length / 2 - tip_l, ry=90)
    screw = s3d.join(head, shaft, tip)
    socket = s3d.at(
        s3d.extrude("socket", s3d.polygon(6, 5.8), 4, both=True), x=-length / 2 + 2, ry=90
    )
    s3d.cut(screw, socket)
    s3d.fillet(screw, 0.8, edges="rim")
    return screw
