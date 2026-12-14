import math

import sand3d as s3d


def bolt_alone():
    b0 = bolt_body()
    return s3d.assembly("bolt_alone", b0)


def bolt_body():
    return s3d.group(
        "bolt_body",
        s3d.transform(bolt("bolt"), x=0, y=0, z=45.78, rx=0, ry=0, rz=0),
    )


def bolt(name, shaft_d=8, shaft_l=63.57, head_d=11.95, head_h=5, thread_l=22.125, pitch=1):
    shaft = s3d.at(s3d.extrude("shank", s3d.circle(shaft_d), shaft_l, both=True), z=8.82)
    head = s3d.at(s3d.extrude("head", s3d.polygon(6, head_d), head_h, both=True), z=43.11)
    threaded = s3d.at(s3d.thread("thread", shaft_d, thread_l, pitch), z=-45.09)
    s3d.join(shaft, head, threaded)
    return shaft
