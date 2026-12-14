import math

import sand3d as s3d


def truck_wheel_alone():
    b0 = truck_wheel_body()
    return s3d.assembly("truck_wheel_alone", b0)


def truck_wheel_body():
    return s3d.group(
        "truck_wheel_body",
        s3d.transform(truck_wheel("truck_wheel"), x=0, y=0, z=21.65, rx=0, ry=0, rz=0),
    )


def truck_wheel(
    name, width=10, diameter=40, bore_d=17.68, bore_depth=3, pin_d=4.63, pin_length=1.4
):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(diameter), width, both=True), ry=90)
    s3d.fillet(wheel, 2.5, edges="all")
    s3d.hole(wheel, bore_d, depth=bore_depth, on=s3d.Frame((width / 2, 0, 0), normal=(1, 0, 0)))
    pin = s3d.at(s3d.extrude("pin", s3d.circle(pin_d), pin_length, both=True), x=2.7, ry=90)
    s3d.join(wheel, pin)
    return wheel
