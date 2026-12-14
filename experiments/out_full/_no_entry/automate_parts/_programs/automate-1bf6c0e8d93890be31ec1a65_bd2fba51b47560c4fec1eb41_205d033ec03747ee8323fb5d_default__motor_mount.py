import math

import sand3d as s3d


def motor_mount_alone():
    b0 = motor_mount_body()
    return s3d.assembly("motor_mount_alone", b0)


def motor_mount_body():
    return s3d.group(
        "motor_mount_body",
        s3d.transform(motor_mount("motor_mount"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def motor_mount(name, width=50.8, span=101.6):
    profile = s3d.poly([(0, -span / 2), (0, span / 2), (-span, span / 2)])
    body = s3d.extrude(name, profile, width, both=True)
    return s3d.at(body, ry=90, z=-span / 2)
