import math

import sand3d as s3d


def pivot_wheel_alone():
    b0 = pivot_wheel_body()
    return s3d.assembly("pivot_wheel_alone", b0)


def pivot_wheel_body():
    return s3d.group(
        "pivot_wheel_body",
        s3d.transform(pivot_wheel("pivot_wheel"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def pivot_wheel(name, wheel_d=30, wheel_t=3, shaft_d=5, shaft_l=25, pin_d=4, pin_l=7):
    wheel = s3d.at(s3d.extrude("wheel", s3d.circle(wheel_d), wheel_t, both=True), z=9)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), z=-5)
    pin = s3d.at(s3d.extrude("pin", s3d.circle(pin_d), pin_l, both=True), x=-10, z=14)
    s3d.join(wheel, shaft, pin)
    return wheel
