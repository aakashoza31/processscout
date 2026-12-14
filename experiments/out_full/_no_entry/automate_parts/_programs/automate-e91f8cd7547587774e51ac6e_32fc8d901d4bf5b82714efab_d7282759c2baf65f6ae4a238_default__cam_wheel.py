import math

import sand3d as s3d


def cam_wheel_alone():
    b0 = cam_wheel_body()
    return s3d.assembly("cam_wheel_alone", b0)


def cam_wheel_body():
    return s3d.group(
        "cam_wheel_body",
        s3d.transform(cam_wheel("cam_wheel"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def cam_wheel(name, width=52.11, depth=51.08, thickness=12.7, bore_d=12.7):
    outer_d = width + 0.1
    wheel = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    wheel = s3d.split(wheel, s3d.Frame(origin=(-16, -13.51, 0), normal=(0.6, 0.8, 0)), keep="above")
    s3d.hole(wheel, bore_d, on=(-4.36, -6.19))
    return wheel
