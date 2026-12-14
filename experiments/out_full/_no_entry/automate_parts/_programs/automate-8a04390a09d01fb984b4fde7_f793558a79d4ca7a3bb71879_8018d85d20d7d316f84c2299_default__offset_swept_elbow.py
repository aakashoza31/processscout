import math

import sand3d as s3d


def offset_swept_elbow_alone():
    b0 = offset_swept_elbow_body()
    return s3d.assembly("offset_swept_elbow_alone", b0)


def offset_swept_elbow_body():
    return s3d.group(
        "offset_swept_elbow_body",
        s3d.transform(offset_swept_elbow("offset_swept_elbow"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def offset_swept_elbow(name, width=25.4, length=63.5, height=76.2, wall=2.54):
    run = length - width / 2
    rise = height - width / 2
    y0 = -length / 2 + width / 2
    z0 = -height / 2
    path = s3d.spline(
        [
            (0, y0, z0),
            (0, y0 + run / 4, z0 + rise * 3 / 4),
            (0, length / 2, height / 2 - width / 2),
        ],
        tangents=((0, 0, 1), (0, 1, 0)),
    )
    outer = s3d.sweep(name, s3d.circle(width), path)
    return s3d.shell(outer, wall, open="start end")
