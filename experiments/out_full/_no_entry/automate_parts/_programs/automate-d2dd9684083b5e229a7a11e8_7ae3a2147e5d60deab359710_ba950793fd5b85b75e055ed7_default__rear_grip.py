import math

import sand3d as s3d


def rear_grip_alone():
    b0 = rear_grip_body()
    return s3d.assembly("rear_grip_alone", b0)


def rear_grip_body():
    return s3d.group(
        "rear_grip_body",
        s3d.transform(rear_grip("rear_grip"), x=0, y=0, z=19, rx=0, ry=0, rz=0),
    )


def rear_grip(name, outer_d=11, bore_d=9, length=38):
    body = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    s3d.hole(body, bore_d)
    return body
