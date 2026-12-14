import sand3d as s3d
import math


def rotary_coupling():
    drive_member = drive_member_body()
    driven_member = member(drive_member, "driven_member", x=14.29, y=-0.05, z=65.71, rx=90, ry=-55, rz=-90)
    return s3d.assembly("rotary_coupling", drive_member, driven_member)


def member(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    driven_member = s3d.at(driven_member_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", driven_member, frame, kind="continuous")
    return driven_member


def drive_member_body():
    coupling_sleeve_1 = coupling_sleeve("coupling_sleeve_1")
    coupling_sleeve_1 = s3d.transform(coupling_sleeve_1, x=-59.61, y=-0.05, z=65.71)
    return s3d.group("drive_member", coupling_sleeve_1)


def driven_member_body(name):
    driven_member_piece = coupling_sleeve(f"{name}_piece")
    driven_member_piece = s3d.transform(driven_member_piece, x=0, y=0, z=-45.37, rx=0, ry=90, rz=-90)
    return s3d.group(name, driven_member_piece)


def coupling_sleeve(name, length=151.61, small_bore=45.88, large_bore=62.71, body_d=87.18):
    half = length / 2
    r_bore = small_bore / 2
    r_large_bore = large_bore / 2
    r_small = large_bore / 2
    r_body = body_d / 2
    x_bore_start = -22.49 - 102.81 / 2
    x_large_start = 53.94 - 39.91 / 2
    x_large_end = 53.94 + 39.91 / 2
    x_step = -11.76
    section = [
        (r_small, -half),
        (r_small, x_step),
        (r_body, x_step),
        (r_body, half),
        (r_large_bore, half),
        (r_large_bore, x_large_start),
        (r_bore, x_large_start),
        (r_bore, x_bore_start),
        (r_bore, -half),
    ]
    sleeve = s3d.revolve(name, section)
    s3d.transform(sleeve, ry=90)
    return sleeve
