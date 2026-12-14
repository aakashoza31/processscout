import math

import sand3d as s3d


def arm_alone():
    b0 = arm_body()
    return s3d.assembly("arm_alone", b0)


def arm_body():
    return s3d.group(
        "arm_body",
        s3d.transform(arm("arm"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def arm(name, length=100, width=30, thickness=10, bore_d=20, bore_x=-39):
    bar = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(bar, bore_d, on=(bore_x, 0))
    return bar
