import math

import sand3d as s3d


def cam_follower_alone():
    b0 = cam_follower_body()
    return s3d.assembly("cam_follower_alone", b0)


def cam_follower_body():
    return s3d.group(
        "cam_follower_body",
        s3d.transform(cam_follower("cam_follower"), x=0, y=0, z=24.05, rx=0, ry=0, rz=0),
    )


def cam_follower(name, bore_d=12.7, shaft_d=44.45, length=25.4):
    body = s3d.extrude(name, s3d.circle(shaft_d), length, both=True)
    s3d.hole(body, bore_d)
    s3d.fillet(body, 1.27, edges="top bottom")
    body = s3d.at(body, rx=90)
    return body
