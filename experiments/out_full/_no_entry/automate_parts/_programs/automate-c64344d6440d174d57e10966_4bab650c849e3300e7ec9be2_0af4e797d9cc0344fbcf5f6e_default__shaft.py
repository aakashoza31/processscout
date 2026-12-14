import math

import sand3d as s3d


def shaft_alone():
    b0 = shaft_body()
    return s3d.assembly("shaft_alone", b0)


def shaft_body():
    return s3d.group(
        "shaft_body",
        s3d.transform(shaft("shaft"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def shaft(name, stem_d=3.6, stem_l=11, head_d=7, head_l=1):
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_l, both=True), z=-0.5)
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_l, both=True), z=5.5)
    return s3d.join(stem, head)
