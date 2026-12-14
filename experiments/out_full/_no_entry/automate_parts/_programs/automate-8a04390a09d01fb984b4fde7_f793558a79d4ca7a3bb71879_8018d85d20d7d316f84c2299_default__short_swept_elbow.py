import math

import sand3d as s3d


def short_swept_elbow_alone():
    b0 = short_swept_elbow_body()
    return s3d.assembly("short_swept_elbow_alone", b0)


def short_swept_elbow_body():
    return s3d.group(
        "short_swept_elbow_body",
        s3d.transform(short_swept_elbow("short_swept_elbow"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def short_swept_elbow(name, width=88.9, depth=76.2, outer_d=25.4, wall=2.54):
    rx = width - outer_d
    ry = depth - outer_d
    cx = width / 2
    cy = -depth / 2
    path = s3d.spline(
        [(cx - rx, cy, 0), (cx - rx * 0.75, cy + ry * 0.75, 0), (cx, cy + ry, 0)],
        tangents=((0, 1, 0), (1, 0, 0)),
    )
    tube = s3d.sweep(name, s3d.circle(outer_d), path)
    return hollow_bend(tube, wall)


def hollow_bend(tube, wall):
    return s3d.shell(tube, wall, open="start end")
