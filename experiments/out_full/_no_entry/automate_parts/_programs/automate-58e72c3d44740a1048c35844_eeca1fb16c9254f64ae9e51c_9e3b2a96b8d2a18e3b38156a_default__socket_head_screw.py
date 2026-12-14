import math

import sand3d as s3d


def socket_head_screw_alone():
    b0 = socket_head_screw_body()
    return s3d.assembly("socket_head_screw_alone", b0)


def socket_head_screw_body():
    return s3d.group(
        "socket_head_screw_body",
        s3d.transform(socket_head_screw("socket_head_screw"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def socket_head_screw(
    name,
    shaft_d=6.35,
    shaft_l=11.94,
    head_d=9.525,
    head_l=6.35,
    tip_d=4.83,
    rim_r=0.51,
    socket_flat=4.76,
    socket_depth=4.825,
):
    top = (shaft_l + (shaft_d - tip_d) / 2 + head_l) / 2
    shoulder = top - head_l
    bottom = -top
    shaft = s3d.at(s3d.cylinder(name, shaft_d, shoulder - bottom), z=bottom)
    shaft = s3d.chamfer(shaft, (shaft_d - tip_d) / 2, edges="bottom", angle=45)
    head = rounded_head(head_d, head_l, rim_r)
    head = s3d.at(head, z=shoulder)
    screw = s3d.join(shaft, head)
    socket_recess(screw, socket_flat, socket_depth)
    return screw


def rounded_head(d, h, r):
    head = s3d.cylinder("head", d, h)
    return s3d.fillet(head, r, edges="top bottom")


def socket_recess(ob, flat, depth):
    profile = s3d.polygon(6, flat / math.cos(math.radians(30)))
    return s3d.pocket(ob, profile, depth=depth, on=ob.face("top").turn(rz=90))
