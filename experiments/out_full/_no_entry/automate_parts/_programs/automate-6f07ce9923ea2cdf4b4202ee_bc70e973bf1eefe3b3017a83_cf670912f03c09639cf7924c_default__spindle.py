import math

import sand3d as s3d


def spindle_alone():
    b0 = spindle_body()
    return s3d.assembly("spindle_alone", b0)


def spindle_body():
    return s3d.group(
        "spindle_body",
        s3d.transform(spindle("spindle"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def spindle(
    name,
    body_d=9.52,
    body_l=75,
    middle_d=6,
    middle_l=17.5,
    tip_d=4,
    tip_l=7.5,
    bore_d=4.5,
    bore_l=20,
):
    body = s3d.at(s3d.extrude("body", s3d.circle(body_d), body_l, both=True), z=-12.5)
    middle = s3d.at(s3d.extrude("middle", s3d.circle(middle_d), middle_l, both=True), z=33.75)
    tip = s3d.at(s3d.extrude("tip", s3d.circle(tip_d), tip_l, both=True), z=46.25)
    part = s3d.join(body, middle, tip)
    bore = s3d.at(s3d.extrude("drill", s3d.circle(bore_d), bore_l, both=True), z=-40)
    point = s3d.at(s3d.cone("point", bore_d, 1.35), z=-29.32)
    return s3d.cut(part, bore, point)
