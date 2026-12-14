import math

import sand3d as s3d


def motor_plate_alone():
    b0 = motor_plate_body()
    return s3d.assembly("motor_plate_alone", b0)


def motor_plate_body():
    return s3d.group(
        "motor_plate_body",
        s3d.transform(motor_plate("motor_plate"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def motor_plate(name, w=38.1, t=7.62, h=38.1):
    plate = s3d.extrude(name, s3d.rect(w, h, chamfer=3.81), t, both=True)
    s3d.hole(plate, 3.8, on=s3d.ring(4, 21.33, start=45))
    s3d.hole(plate, 12.7, on=(0, 0), depth=1.65)
    s3d.hole(plate, 17.46, on=(0, 0), depth=5.97)
    s3d.hole(plate, 2.92, on=[(3.17, -12.3), (-3.17, 12.3)])
    s3d.hole(plate, 4.04, on=[(-9.53, 15.24), (9.53, 15.24)])
    s3d.hole(plate, 4.32, on=[(-2.16, -14.12), (2.16, 14.12)])
    plate = s3d.at(plate, rx=90)
    return plate
