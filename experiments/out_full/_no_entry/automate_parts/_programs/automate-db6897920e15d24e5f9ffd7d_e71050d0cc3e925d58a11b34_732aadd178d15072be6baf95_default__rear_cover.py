import math

import sand3d as s3d


def rear_cover_alone():
    b0 = rear_cover_body()
    return s3d.assembly("rear_cover_alone", b0)


def rear_cover_body():
    return s3d.group(
        "rear_cover_body",
        s3d.transform(rear_cover("rear_cover"), x=0, y=0, z=33.05, rx=0, ry=0, rz=0),
    )


def rear_cover(name):
    plate = s3d.extrude(name, s3d.circle(56), 10, both=True)
    upper = s3d.extrude("upper_ear", s3d.rect(21, 11, r=4), 10, both=True)
    lower = s3d.extrude("lower_ear", s3d.rect(12, 11, r=4), 10, both=True)
    s3d.transform(upper, y=28)
    s3d.transform(lower, y=-28)
    s3d.join(plate, upper, lower)
    s3d.hole(plate, 3.9, on=(0, -29))
    s3d.hole(plate, 3.9, on=(5.05, 28.35))
    s3d.hole(plate, 6, on=(-12.22, 28.49))
    s3d.hole(plate, 6, on=(12.21, 28.49))
    s3d.hole(plate, 10, on=s3d.grid(2, 1, 17.4).move(y=-31.83))
    s3d.hole(plate, 8.4, on=(0, -28.85))
    return s3d.transform(plate, rx=90)
