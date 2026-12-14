import math

import sand3d as s3d


def frame_alone():
    b0 = frame_body()
    return s3d.assembly("frame_alone", b0)


def frame_body():
    return s3d.group(
        "frame_body",
        s3d.transform(frame("frame"), x=0, y=0, z=76.2, rx=0, ry=0, rz=0),
    )


def frame(name, w=127, d=25.4, h=152.4, hole_d=15.88, pitch=114.3):
    ob = s3d.extrude(name, s3d.rect(w, h), d, both=True)
    opening = s3d.extrude("opening", s3d.rect(w - 25.4, h - 25.4), d + 2, both=True)
    s3d.cut(ob, opening)
    ob = s3d.at(ob, rx=90)
    frames = [
        s3d.Frame((63.5, 0, 38.1), normal=(1, 0, 0)),
        s3d.Frame((-63.5, 0, 38.1 - pitch), normal=(-1, 0, 0)),
    ]
    s3d.hole(ob, hole_d, depth=12.7, on=frames)
    return ob
