import math

import sand3d as s3d


def end_stop_alone():
    b0 = end_stop_body()
    return s3d.assembly("end_stop_alone", b0)


def end_stop_body():
    return s3d.group(
        "end_stop_body",
        s3d.transform(end_stop("end_stop"), x=0, y=0, z=40, rx=0, ry=0, rz=0),
    )


def end_stop(name, w=40, length=800, h=80, wall=2):
    outer = s3d.extrude(name, s3d.rect(w, h), length, both=True)
    inner = s3d.extrude(
        "inner opening", s3d.rect(w - 2 * wall, h - 2 * wall), length + 2 * wall, both=True
    )
    inner = s3d.transform(inner, rx=90)
    outer = s3d.transform(outer, rx=90)
    return s3d.cut(outer, inner)
