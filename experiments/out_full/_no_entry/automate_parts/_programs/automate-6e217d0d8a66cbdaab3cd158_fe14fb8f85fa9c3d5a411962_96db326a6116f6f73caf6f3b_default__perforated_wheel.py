import math

import sand3d as s3d


def perforated_wheel_alone():
    b0 = perforated_wheel_body()
    return s3d.assembly("perforated_wheel_alone", b0)


def perforated_wheel_body():
    return s3d.group(
        "perforated_wheel_body",
        s3d.transform(perforated_wheel("perforated_wheel"), x=0, y=0, z=53.4, rx=0, ry=0, rz=0),
    )


def perforated_wheel(name, diameter=100, thickness=4, large_d=20, small_d=4.5, center_d=6.5):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, large_d, on=s3d.ring(8, 35))
    s3d.hole(plate, small_d, on=s3d.ring(4, 15))
    s3d.hole(plate, center_d)
    tabs = s3d.at(
        s3d.extrude("tab", s3d.rect(4, 4, r=1), thickness, both=True), on=s3d.ring(16, 51.4)
    )
    s3d.join(plate, tabs)
    return s3d.at(plate, rx=90)
