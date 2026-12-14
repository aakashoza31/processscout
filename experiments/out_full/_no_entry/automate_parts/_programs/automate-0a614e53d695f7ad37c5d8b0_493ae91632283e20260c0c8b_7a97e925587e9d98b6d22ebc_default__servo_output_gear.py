import math

import sand3d as s3d


def servo_output_gear_alone():
    b0 = servo_output_gear_body()
    return s3d.assembly("servo_output_gear_alone", b0)


def servo_output_gear_body():
    return s3d.group(
        "servo_output_gear_body",
        s3d.transform(servo_output_gear("servo_output_gear"), x=0, y=0, z=3.52, rx=0, ry=0, rz=0),
    )


def servo_output_gear(name, diameter=5, height=7.05, bore_d=1.5, tooth_d=0.16, tooth_radius=2.42):
    gear = s3d.extrude(name, s3d.circle(diameter - tooth_d), height, both=True)
    tooth = s3d.extrude(name + "_tooth", s3d.circle(tooth_d), height, both=True)
    teeth = s3d.at(tooth, on=s3d.ring(32, tooth_radius))
    s3d.join(gear, teeth)
    s3d.hole(gear, bore_d)
    return gear
