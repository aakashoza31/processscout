import math

import sand3d as s3d


def drive_motor_alone():
    b0 = drive_motor_body()
    return s3d.assembly("drive_motor_alone", b0)


def drive_motor_body():
    return s3d.group(
        "drive_motor_body",
        s3d.transform(drive_motor("drive_motor"), x=0, y=0, z=101.6, rx=0, ry=0, rz=0),
    )


def drive_motor(name, diameter=152.4, body_height=177.8, shaft_d=12.7, shaft_length=25.4):
    body = s3d.extrude("housing", s3d.circle(diameter), body_height, both=True)
    s3d.fillet(body, 25.4, edges="top bottom")
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_length), z=body_height / 2)
    s3d.join(body, shaft)
    return s3d.transform(body, z=-12.7)
