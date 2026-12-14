import math

import sand3d as s3d


def drive_wheel_alone():
    b0 = drive_wheel_body()
    return s3d.assembly("drive_wheel_alone", b0)


def drive_wheel_body():
    return s3d.group(
        "drive_wheel_body",
        s3d.transform(drive_wheel("drive_wheel"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def drive_wheel(name, diameter=40, thickness=10, recess_width=2, recess_depth=1, count=6, pitch=5):
    wheel = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    cut_recesses(wheel, recess_width, recess_depth, count, pitch)
    return wheel


def cut_recesses(wheel, width, depth, count, pitch):
    s3d.pocket(wheel, s3d.rect(width, width), depth, on=s3d.grid(count, 1, pitch).move(z=5))
