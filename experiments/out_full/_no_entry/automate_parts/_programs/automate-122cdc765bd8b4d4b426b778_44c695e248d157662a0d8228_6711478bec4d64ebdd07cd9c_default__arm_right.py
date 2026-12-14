import math

import sand3d as s3d


def arm_right_alone():
    b0 = arm_right_body()
    return s3d.assembly("arm_right_alone", b0)


def arm_right_body():
    return s3d.group(
        "arm_right_body",
        s3d.transform(arm_right("arm_right"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def arm_right(name, length=359.85, width=36, thickness=12):
    half = length / 2
    inset = 8
    shoulder = half - 18
    profile = s3d.poly(
        [
            (-half, -width / 2),
            (-half, width / 2),
            (half, width / 2),
            (half, -width / 2),
            (shoulder, -width / 2),
            (shoulder, -width / 2 + inset),
            (-shoulder, -width / 2 + inset),
            (-shoulder, -width / 2),
            (-half, -width / 2),
        ]
    )
    body = s3d.extrude(name, profile, thickness, both=True)
    s3d.hole(body, 4, on=[(-169.93, -10), (-169.93, 10), (169.92, 10), (169.92, -10)])
    return body
