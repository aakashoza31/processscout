import math

import sand3d as s3d


def drive_wheel_alone():
    b0 = drive_wheel_body()
    return s3d.assembly("drive_wheel_alone", b0)


def drive_wheel_body():
    return s3d.group(
        "drive_wheel_body",
        s3d.transform(drive_wheel("drive_wheel"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def drive_wheel(
    name,
    diameter=40,
    thickness=4,
    groove_outer=33.73,
    groove_inner=29.73,
    small_d=13.16,
    small_pitch=20,
    recess_depth=3,
):
    wheel = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    groove = s3d.at(s3d.tube("groove", groove_outer, groove_inner, recess_depth), z=0.5)
    s3d.cut(wheel, groove)
    return s3d.at(wheel, rx=90)
