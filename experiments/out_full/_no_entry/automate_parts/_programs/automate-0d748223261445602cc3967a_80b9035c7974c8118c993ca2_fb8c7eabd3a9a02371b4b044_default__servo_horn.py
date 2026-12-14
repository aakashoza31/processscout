import math

import sand3d as s3d


def servo_horn_alone():
    b0 = servo_horn_body()
    return s3d.assembly("servo_horn_alone", b0)


def servo_horn_body():
    return s3d.group(
        "servo_horn_body",
        s3d.transform(servo_horn("servo_horn"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def servo_horn(name, d=20, t=2, hole_d=3.2, center_d=3, pitch_r=7):
    plate = s3d.extrude(name, s3d.circle(d), t, both=True)
    s3d.hole(plate, hole_d, on=s3d.ring(4, pitch_r))
    s3d.hole(plate, center_d)
    return plate
