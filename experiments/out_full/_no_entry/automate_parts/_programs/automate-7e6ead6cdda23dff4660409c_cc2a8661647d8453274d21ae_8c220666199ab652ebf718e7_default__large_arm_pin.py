import math

import sand3d as s3d


def large_arm_pin_alone():
    b0 = large_arm_pin_body()
    return s3d.assembly("large_arm_pin_alone", b0)


def large_arm_pin_body():
    return s3d.group(
        "large_arm_pin_body",
        s3d.transform(large_arm_pin("large_arm_pin"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def large_arm_pin(name, length=50, diameter=15, pin_diameter=10, pin_length=5):
    barrel = s3d.extrude(name + "_barrel", s3d.circle(diameter), length - 2 * pin_length, both=True)
    barrel = s3d.at(barrel, rx=90)
    pins = pin_pair(name, pin_diameter, pin_length, length / 2 - pin_length / 2)
    s3d.join(barrel, pins)
    return barrel


def pin_pair(name, diameter, length, offset):
    pin = s3d.extrude(name + "_pin", s3d.circle(diameter), length, both=True)
    pin = s3d.at(pin, rx=90, y=offset)
    other = s3d.transform(s3d.copy(pin), mirror="y")
    s3d.join(pin, other)
    return pin
