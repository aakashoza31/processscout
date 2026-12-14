import math

import sand3d as s3d


def small_wheel_alone():
    b0 = small_wheel_body()
    return s3d.assembly("small_wheel_alone", b0)


def small_wheel_body():
    return s3d.group(
        "small_wheel_body",
        s3d.transform(small_wheel("small_wheel"), x=0, y=0, z=6.38, rx=0, ry=0, rz=0),
    )


def small_wheel(name, diameter=34.25, disk_t=4.25, hub_d=6.3, bore_d=3.4, lower_l=6.59, upper_l=2):
    disk = s3d.at(s3d.extrude("wheel disk", s3d.circle(diameter), disk_t, both=True), z=2.29)
    lower = s3d.at(s3d.extrude("lower shaft", s3d.circle(hub_d), lower_l, both=True), z=-3.08)
    upper = s3d.at(s3d.extrude("upper shaft", s3d.circle(hub_d), upper_l, both=True), z=5.38)
    wheel = s3d.join(disk, lower, upper)
    s3d.hole(wheel, bore_d)
    return wheel
