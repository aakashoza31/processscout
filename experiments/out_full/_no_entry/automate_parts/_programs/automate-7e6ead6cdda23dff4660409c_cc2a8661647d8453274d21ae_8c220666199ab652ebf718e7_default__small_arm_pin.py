import math

import sand3d as s3d


def small_arm_pin_alone():
    b0 = small_arm_pin_body()
    return s3d.assembly("small_arm_pin_alone", b0)


def small_arm_pin_body():
    return s3d.group(
        "small_arm_pin_body",
        s3d.transform(small_arm_pin("small_arm_pin"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def small_arm_pin(name, width=15, length=40, shoulder_d=15, end_d=10):
    shoulder_length = length - 2 * ((length - 30) / 2)
    end_length = (length - 30) / 2
    shoulder = s3d.at(
        s3d.extrude("shoulder", s3d.circle(shoulder_d), shoulder_length, both=True), rx=90
    )
    end_a = s3d.at(
        s3d.extrude("end_a", s3d.circle(end_d), end_length, both=True),
        rx=90,
        y=-(length - end_length) / 2,
    )
    end_b = s3d.at(
        s3d.extrude("end_b", s3d.circle(end_d), end_length, both=True),
        rx=90,
        y=(length - end_length) / 2,
    )
    return s3d.join(shoulder, end_a, end_b)
