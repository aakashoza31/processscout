import math

import sand3d as s3d


def hinge_pin_alone():
    b0 = hinge_pin_body()
    return s3d.assembly("hinge_pin_alone", b0)


def hinge_pin_body():
    return s3d.group(
        "hinge_pin_body",
        s3d.transform(hinge_pin("hinge_pin"), x=0, y=0, z=9.14, rx=0, ry=0, rz=0),
    )


def hinge_pin(
    name, width=6.35, depth=6.35, height=18.29, bore_d=4.95, upper_bore_d=5.13, shaft_d=5.08
):
    body_h = 12.7
    body_z = -2.79
    body = s3d.at(s3d.extrude(name, s3d.rect(width, depth), body_h, both=True), z=body_z)
    lower_bore = s3d.at(s3d.extrude("lower_bore", s3d.circle(bore_d), 5.21, both=True), z=-6.54)
    upper_bore = s3d.at(
        s3d.extrude("upper_bore", s3d.circle(upper_bore_d), 3.94, both=True), z=-1.97
    )
    s3d.cut(body, lower_bore, upper_bore)
    stem = s3d.at(s3d.thread("thread", shaft_d, 5.08, 1.0), z=3.56)
    s3d.join(body, stem)
    return body
