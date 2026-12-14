import math

import sand3d as s3d


def outer_sleeve_alone():
    b0 = outer_sleeve_body()
    return s3d.assembly("outer_sleeve_alone", b0)


def outer_sleeve_body():
    return s3d.group(
        "outer_sleeve_body",
        s3d.transform(outer_sleeve("outer_sleeve"), x=0, y=0, z=21, rx=0, ry=0, rz=0),
    )


def outer_sleeve(
    name, length=143, diameter=42, bore_d=26, step_d=31.71, step_length=22.72, step_x=20.14
):
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), ry=90)
    bore_length = length - 5
    bore_center = 2.5
    bore = s3d.at(
        s3d.extrude("bore", s3d.circle(bore_d), bore_length, both=True), ry=90, x=bore_center
    )
    s3d.cut(body, bore)
    step = s3d.at(s3d.extrude("step", s3d.circle(step_d), step_length, both=True), ry=90, x=step_x)
    s3d.cut(body, step)
    return body
