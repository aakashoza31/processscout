import math

import sand3d as s3d


def frame_alone():
    b0 = frame_body()
    return s3d.assembly("frame_alone", b0)


def frame_body():
    return s3d.group(
        "frame_body",
        s3d.transform(frame("frame"), x=0, y=0, z=482.6, rx=0, ry=0, rz=0),
    )


def frame(name, w=1219.2, d=95.25, h=965.2):
    rail = (h - 863.6) / 2
    base = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    opening_h = h - 2 * rail
    left = s3d.at(s3d.extrude("opening", s3d.rect(381, d * 2), opening_h, both=True), x=-368.3)
    right = s3d.at(s3d.extrude("opening", s3d.rect(381, d * 2), opening_h, both=True), x=368.3)
    center = s3d.extrude("opening", s3d.rect(254, d * 2), opening_h, both=True)
    s3d.cut(base, left, right, center)
    return base
