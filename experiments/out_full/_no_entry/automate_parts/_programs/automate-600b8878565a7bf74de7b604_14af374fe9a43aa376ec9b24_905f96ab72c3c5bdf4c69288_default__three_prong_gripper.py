import math

import sand3d as s3d


def three_prong_gripper_alone():
    b0 = three_prong_gripper_body()
    return s3d.assembly("three_prong_gripper_alone", b0)


def three_prong_gripper_body():
    return s3d.group(
        "three_prong_gripper_body",
        s3d.transform(three_prong_gripper("three_prong_gripper"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def three_prong_gripper(name, body_d=20, length=15, prong_d=4, prong_length=15, radius=7):
    hub = s3d.extrude("hub", s3d.circle(body_d), length, both=True)
    hub = s3d.at(hub, ry=90, x=-length / 2)
    prong = s3d.extrude("prong", s3d.circle(prong_d), prong_length, both=True)
    frame = s3d.Frame(origin=(prong_length / 2, 0, 0), normal=(1, 0, 0))
    prongs = s3d.at(prong, on=s3d.ring(3, radius, start=90, on=frame))
    s3d.join(hub, prongs)
    return hub
