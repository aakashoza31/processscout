import math

import sand3d as s3d


def long_coupler_alone():
    b0 = long_coupler_body()
    return s3d.assembly("long_coupler_alone", b0)


def long_coupler_body():
    return s3d.group(
        "long_coupler_body",
        s3d.transform(long_coupler("long_coupler"), x=0, y=0, z=1.27, rx=0, ry=0, rz=0),
    )


def long_coupler(name, length=111.76, width=10.16, thickness=2.54, hole_d=6.35, spacing=101.6):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 1, spacing, 0))
    return plate
