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
    body_len=25,
    shaft_d=8,
    shaft_len=50,
    upper_d=6,
    upper_len=17.5,
    tip_d=4,
    tip_len=7.5,
    bore_d=4.5,
    bore_len=20,
):
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_len, both=True), z=-37.5)
    main = s3d.extrude(name, s3d.circle(shaft_d), shaft_len, both=True)
    shoulder = s3d.at(s3d.extrude(name, s3d.circle(upper_d), upper_len, both=True), z=33.75)
    end = s3d.at(s3d.extrude(name, s3d.circle(tip_d), tip_len, both=True), z=46.25)
    part = s3d.join(body, main, shoulder, end)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), bore_len, both=True), z=-40)
    point = s3d.at(s3d.cone("drill_point", bore_d, 2.7), z=-28.65)
    s3d.cut(part, bore, point)
    return part
