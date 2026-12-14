import math

import sand3d as s3d


def motor_mount_plate_alone():
    b0 = motor_mount_plate_body()
    return s3d.assembly("motor_mount_plate_alone", b0)


def motor_mount_plate_body():
    return s3d.group(
        "motor_mount_plate_body",
        s3d.transform(motor_mount_plate("motor_mount_plate"), x=0, y=0, z=21, rx=0, ry=0, rz=0),
    )


def motor_mount_plate(
    name, length=324, thickness=15, height=42, bore_d=20, bolt_d=4, bolt_radius=15
):
    plate = s3d.extrude(name, s3d.rect(length, height), thickness, both=True)
    plate = s3d.transform(plate, rx=90)
    s3d.hole(plate, bolt_d, depth=thickness, on=s3d.ring(4, bolt_radius).move(x=141))
    s3d.hole(plate, bore_d, depth=14, on=s3d.local(plate, 141, -0.5, 0, rx=90))
    return plate
