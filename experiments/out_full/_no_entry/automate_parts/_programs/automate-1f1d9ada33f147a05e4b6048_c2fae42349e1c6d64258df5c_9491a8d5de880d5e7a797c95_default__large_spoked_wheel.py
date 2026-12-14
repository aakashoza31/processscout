import math

import sand3d as s3d


def large_spoked_wheel_alone():
    b0 = large_spoked_wheel_body()
    return s3d.assembly("large_spoked_wheel_alone", b0)


def large_spoked_wheel_body():
    return s3d.group(
        "large_spoked_wheel_body",
        s3d.transform(large_spoked_wheel("large_spoked_wheel"), x=0, y=0, z=70, rx=0, ry=0, rz=0),
    )


def large_spoked_wheel(name, diameter=140, thickness=1.59, opening_d=127.3, bore_d=6.1):
    rim = s3d.at(s3d.extrude("rim", s3d.circle(diameter), thickness, both=True), rx=90)
    aperture = s3d.at(
        s3d.extrude("aperture", s3d.circle(opening_d), thickness * 2, both=True), rx=90
    )
    wheel = s3d.cut(rim, aperture)
    hub_d = diameter * 0.115
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), thickness, both=True), rx=90)
    width = thickness * 6
    length = (opening_d - hub_d) / 2
    spoke = s3d.extrude("spoke", s3d.rect(width, thickness), length, both=True)
    spoke = s3d.at(spoke, z=(opening_d + hub_d) / 4)
    second = s3d.transform(s3d.copy(spoke), ry=120)
    third = s3d.transform(s3d.copy(spoke), ry=240)
    s3d.join(wheel, hub, spoke, second, third)
    s3d.hole(wheel, bore_d, depth=thickness)
    return wheel
