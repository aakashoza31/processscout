import math

import sand3d as s3d


def mounting_screw_alone():
    b0 = mounting_screw_body()
    return s3d.assembly("mounting_screw_alone", b0)


def mounting_screw_body():
    return s3d.group(
        "mounting_screw_body",
        s3d.transform(mounting_screw("mounting_screw"), x=0, y=0, z=15.16, rx=0, ry=0, rz=0),
    )


def mounting_screw(
    name,
    length=30,
    shaft_d=3,
    head_d=5.6,
    pitch=0.5,
    head_h=1.3,
    drive_w=0.8,
    drive_l=3.4,
    drive_depth=1.8,
):
    threaded = s3d.at(s3d.thread(name, shaft_d, length - head_h, pitch), z=-length / 2)
    head = s3d.at(s3d.cone("head", shaft_d, head_h, d2=head_d), z=length / 2 - head_h)
    screw = s3d.join(threaded, head)
    return cross_drive(screw, drive_w, drive_l, drive_depth, length / 2)


def cross_drive(ob, width, length, depth, top):
    drive = s3d.extrude("drive", s3d.rect(width, length), depth)
    cross = s3d.join(drive, s3d.transform(s3d.copy(drive), rz=90))
    return s3d.cut(ob, s3d.at(cross, z=top - depth))
