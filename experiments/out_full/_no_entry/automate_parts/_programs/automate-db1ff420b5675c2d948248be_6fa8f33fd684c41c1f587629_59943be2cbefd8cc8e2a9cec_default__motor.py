import math

import sand3d as s3d


def motor_alone():
    b0 = motor_body()
    return s3d.assembly("motor_alone", b0)


def motor_body():
    return s3d.group(
        "motor_body",
        s3d.transform(motor("motor"), x=0, y=0, z=112.5, rx=0, ry=0, rz=0),
    )


def motor(name, vertical_d=34.76, vertical_l=182.03, cross_d=50, cross_l=40):
    vertical = s3d.at(
        s3d.extrude("vertical_shaft", s3d.circle(vertical_d), vertical_l, both=True), z=21.49
    )
    horizontal = s3d.at(
        s3d.extrude("cross_shaft", s3d.circle(cross_d), cross_l, both=True), z=-87.5, ry=90
    )
    s3d.join(vertical, horizontal)
    return vertical
