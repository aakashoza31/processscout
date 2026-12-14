import math

import sand3d as s3d


def arm_alone():
    b0 = arm_body()
    return s3d.assembly("arm_alone", b0)


def arm_body():
    return s3d.group(
        "arm_body",
        s3d.transform(arm("arm"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def arm(name, length=135.87, width=38.53, thickness=25.4, bore_d=27.56):
    ob = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(ob, bore_d, on=s3d.local(ob, x=-47.75, y=-0.18, z=0))
    return ob
