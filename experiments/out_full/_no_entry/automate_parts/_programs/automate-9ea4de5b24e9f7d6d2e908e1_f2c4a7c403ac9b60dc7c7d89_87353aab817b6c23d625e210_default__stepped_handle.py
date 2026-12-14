import math

import sand3d as s3d


def stepped_handle_alone():
    b0 = stepped_handle_body()
    return s3d.assembly("stepped_handle_alone", b0)


def stepped_handle_body():
    return s3d.group(
        "stepped_handle_body",
        s3d.transform(stepped_handle("stepped_handle"), x=0, y=0, z=13.53, rx=0, ry=0, rz=0),
    )


def stepped_handle(
    name,
    body_d=25,
    body_l=43.2,
    neck_d=14.74,
    neck_l=3.78,
    stem_d=20,
    stem_l=24.21,
    bore_d=6,
    bore_l=17.2,
):
    body = s3d.at(s3d.extrude("body", s3d.circle(body_d), body_l, both=True), y=-15.9, rx=90)
    neck = s3d.at(s3d.extrude("neck", s3d.circle(neck_d), neck_l, both=True), y=10.24, rx=90)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_l, both=True), y=25.4, rx=90)
    lower = s3d.at(s3d.cone("lower_transition", neck_d, 5.68, d2=body_d), y=7.03 + 2.84, rx=90)
    upper = s3d.at(s3d.cone("upper_transition", neck_d, 4.96, d2=stem_d), y=12.71 + 2.48, rx=90)
    part = s3d.join(body, neck, stem, lower, upper)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), bore_l, both=True), y=28.9, rx=90)
    point = s3d.at(s3d.cone("drill_point", bore_d, 1.8), y=20.3, rx=90)
    s3d.cut(part, bore, point)
    return part
