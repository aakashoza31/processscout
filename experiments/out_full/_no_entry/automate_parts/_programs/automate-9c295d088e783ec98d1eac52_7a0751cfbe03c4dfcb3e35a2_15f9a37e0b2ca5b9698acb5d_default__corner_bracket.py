import math

import sand3d as s3d


def corner_bracket_alone():
    b0 = corner_bracket_body()
    return s3d.assembly("corner_bracket_alone", b0)


def corner_bracket_body():
    return s3d.group(
        "corner_bracket_body",
        s3d.transform(corner_bracket("corner_bracket"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def corner_bracket(
    name,
    length=152.4,
    width=76.2,
    height=76.2,
    thickness=6.35,
    pin_d=8,
    pin_length=25.4,
    upper_pin_z=21.83,
    lower_pin_z=-6.52,
    foot_pin_y=28.32,
):
    upright = s3d.at(
        s3d.extrude(name, s3d.rect(length, thickness), height, both=True),
        y=(-width + thickness) / 2,
    )
    foot = s3d.at(
        s3d.extrude("foot", s3d.rect(length, width - thickness), thickness, both=True),
        y=thickness / 2,
        z=(-height + thickness) / 2,
    )
    bracket = s3d.join(upright, foot)
    bracket = horizontal_pins(
        bracket,
        pin_d,
        pin_length,
        length / 3,
        -width / 2 + thickness + pin_length / 2,
        lower_pin_z,
        upper_pin_z,
    )
    bracket = foot_pins(bracket, pin_d, pin_length, length / 3, foot_pin_y, -height / 2 + thickness)
    return bracket


def horizontal_pins(bracket, diameter, reach, pitch, y, low, high):
    pin = s3d.at(s3d.extrude("side_pin", s3d.circle(diameter), reach, both=True), rx=90)
    pair = s3d.at(pin, on=s3d.grid(2, 1, 2 * pitch), y=y, z=low)
    middle = s3d.at(
        s3d.extrude("upper_pin", s3d.circle(diameter), reach, both=True), rx=90, y=y, z=high
    )
    return s3d.join(bracket, pair, middle)


def foot_pins(bracket, diameter, reach, pitch, y, z):
    pin = s3d.extrude("foot_pin", s3d.circle(diameter), reach)
    pins = s3d.at(pin, on=s3d.grid(2, 1, pitch), y=y, z=z)
    return s3d.join(bracket, pins)
