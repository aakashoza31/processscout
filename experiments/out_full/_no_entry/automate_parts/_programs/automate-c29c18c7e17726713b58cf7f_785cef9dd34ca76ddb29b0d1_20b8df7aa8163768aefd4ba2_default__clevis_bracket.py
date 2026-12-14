import math

import sand3d as s3d


def clevis_bracket_alone():
    b0 = clevis_bracket_body()
    return s3d.assembly("clevis_bracket_alone", b0)


def clevis_bracket_body():
    return s3d.group(
        "clevis_bracket_body",
        s3d.transform(clevis_bracket("clevis_bracket"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def clevis_bracket(name, w=30, d=40, h=50):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    opening = s3d.at(s3d.extrude("opening", s3d.rect(w, 30), 30, both=True), y=-5)
    body = s3d.cut(body, opening)
    s3d.hole(body, 10, on=s3d.Frame((0, -5, 20)), depth=10)
    s3d.hole(body, 10, on=s3d.Frame((0, -5, -20)), depth=10)
    s3d.hole(body, 10, on=s3d.Frame((0.59, 15, 0.39), normal=(0, 1, 0)), depth=10)
    return body
