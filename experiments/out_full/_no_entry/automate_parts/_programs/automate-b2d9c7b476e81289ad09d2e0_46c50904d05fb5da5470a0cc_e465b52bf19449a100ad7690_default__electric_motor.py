import math

import sand3d as s3d


def electric_motor_alone():
    b0 = electric_motor_body()
    return s3d.assembly("electric_motor_alone", b0)


def electric_motor_body():
    return s3d.group(
        "electric_motor_body",
        s3d.transform(electric_motor("electric_motor"), x=0, y=0, z=10.5, rx=0, ry=0, rz=0),
    )


def electric_motor(
    name, body_d=21, body_l=21, shaft_d=1, shaft_l=10, step_d=4, step_l=2, collar_d=18, collar_l=2
):
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_l, both=True), x=7, ry=90)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), x=-12.5, ry=90)
    step = s3d.at(s3d.extrude("step", s3d.circle(step_d), step_l, both=True), x=-6.5, ry=90)
    collar = s3d.at(s3d.extrude("collar", s3d.circle(collar_d), collar_l, both=True), x=-4.5, ry=90)
    s3d.join(body, shaft, step, collar)
    return body
