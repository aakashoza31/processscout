import math

import sand3d as s3d


def idler_pulley_mount_alone():
    b0 = idler_pulley_mount_body()
    return s3d.assembly("idler_pulley_mount_alone", b0)


def idler_pulley_mount_body():
    return s3d.group(
        "idler_pulley_mount_body",
        s3d.transform(idler_pulley_mount("idler_pulley_mount"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def idler_pulley_mount(name, w=20, d=21, h=10, arm=4.5, back=3, bore_d=5.5, bore_y=-5.5, edge_r=1):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    body = round_outside(body, edge_r)
    body = open_slot(body, w - 2 * arm, d - back, h, -back / 2)
    body = cross_bores(body, bore_d, w, bore_y, d)
    return body


def round_outside(body, r):
    return s3d.fillet(body, r)


def open_slot(body, width, length, height, y):
    tool = s3d.at(s3d.extrude("slot", s3d.rect(width, length), height, both=True), y=y)
    return s3d.cut(body, tool)


def cross_bores(body, diameter, width, y, depth):
    body = s3d.hole(body, diameter, on=s3d.Frame((width / 2, y, 0), normal=(1, 0, 0)))
    return s3d.hole(body, diameter, on=s3d.Frame((0, depth / 2, 0), normal=(0, 1, 0)))
