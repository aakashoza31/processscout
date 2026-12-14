import math

import sand3d as s3d


def sliding_carriage_alone():
    b0 = sliding_carriage_body()
    return s3d.assembly("sliding_carriage_alone", b0)


def sliding_carriage_body():
    return s3d.group(
        "sliding_carriage_body",
        s3d.transform(sliding_carriage("sliding_carriage"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def sliding_carriage(name, w=60, length=160, height=30, pin_d=10, pin_h=10, spacing=40, bevel=1):
    plate_h = height - pin_h
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, length), plate_h, both=True), z=-pin_h / 2)
    add_bores(plate, pin_d, pin_h, spacing, bevel)
    pins = make_pins(pin_d, pin_h, spacing, bevel, height / 2 - pin_h)
    return s3d.join(plate, pins)


def add_bores(plate, diameter, depth, spacing, bevel):
    frames = s3d.grid(1, 2, 0, spacing * 2, on=plate.face("bottom"))
    return s3d.hole(plate, diameter, depth=depth, csk=(diameter + 2 * bevel, 90), on=frames)


def make_pins(diameter, height, spacing, bevel, base):
    pin = s3d.extrude("pin", s3d.circle(diameter), height)
    s3d.chamfer(pin, bevel, edges="top")
    return s3d.at(pin, on=s3d.grid(1, 2, 0, spacing * 2), z=base)
