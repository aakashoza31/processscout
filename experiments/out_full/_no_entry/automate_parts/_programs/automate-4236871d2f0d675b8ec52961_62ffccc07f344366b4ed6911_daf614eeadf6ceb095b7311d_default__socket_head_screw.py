import math

import sand3d as s3d


def socket_head_screw_alone():
    b0 = socket_head_screw_body()
    return s3d.assembly("socket_head_screw_alone", b0)


def socket_head_screw_body():
    return s3d.group(
        "socket_head_screw_body",
        s3d.transform(socket_head_screw("socket_head_screw"), x=0, y=0, z=4.15, rx=0, ry=0, rz=0),
    )


def socket_head_screw(
    name,
    shaft_d=4.8,
    shaft_l=12.7,
    head_d=7.747,
    head_l=4.83,
    socket_flat=4.76,
    socket_depth=3.81,
    pitch=0.794,
    shoulder_y=4.2,
):
    shaft = v_thread(name, shaft_d, shaft_l, pitch)
    shaft = s3d.at(shaft, rx=90, y=shoulder_y)
    head = s3d.at(s3d.cylinder("head", head_d, head_l), rx=90, y=shoulder_y + head_l)
    screw = s3d.join(shaft, head)
    return hex_socket(screw, socket_flat, socket_depth, shoulder_y + head_l)


def v_thread(name, d, length, pitch):
    depth = pitch * math.sqrt(3) / 2
    shaft = s3d.cylinder(name, d, length)
    profile = s3d.poly([(-pitch / 20, -pitch / 2), (depth, 0), (-pitch / 20, pitch / 2)])
    groove = s3d.sweep("groove", profile, s3d.helix(d, pitch, length + pitch * 2), frenet=True)
    groove = s3d.at(groove, z=-pitch / 2)
    return s3d.cut(shaft, groove)


def hex_socket(ob, flat, depth, top):
    frame = s3d.Frame((0, top, 0), normal=(0, 1, 0), up=(0, 0, 1))
    return s3d.pocket(ob, s3d.polygon(6, flat / math.cos(math.radians(30))), depth=depth, on=frame)
