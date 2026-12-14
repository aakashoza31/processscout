import math

import sand3d as s3d


def drive_wheel_alone():
    b0 = drive_wheel_body()
    return s3d.assembly("drive_wheel_alone", b0)


def drive_wheel_body():
    return s3d.group(
        "drive_wheel_body",
        s3d.transform(drive_wheel("drive_wheel"), x=0, y=0, z=28.98, rx=0, ry=0, rz=0),
    )


def drive_wheel(
    name,
    diameter=50,
    thickness=16,
    bore_d=10.2,
    radial_d=8,
    groove_r=2.5,
    radial_depth=15,
    axis_x=0.11,
):
    radius = diameter / 2
    half = thickness / 2
    outline = s3d.poly(
        [
            (0, -half),
            (radius, -half),
            (radius, -groove_r),
            s3d.arc(center=(radius, 0), r=groove_r, start=-90, end=-270),
            (radius, half),
            (0, half),
        ]
    )
    wheel = s3d.at(s3d.revolve(name, outline), rx=90, x=axis_x)
    wheel = axle_bore(wheel, bore_d, thickness, axis_x)
    wheel = radial_bore(wheel, radial_d, radial_depth, radius + axis_x)
    return wheel


def axle_bore(wheel, diameter, thickness, axis_x):
    return s3d.hole(
        wheel, diameter, on=s3d.Frame(origin=(axis_x, thickness / 2, 0), normal=(0, 1, 0))
    )


def radial_bore(wheel, diameter, depth, outside_x):
    return s3d.hole(
        wheel, diameter, depth=depth, on=s3d.Frame(origin=(outside_x, 0, 0), normal=(1, 0, 0))
    )
