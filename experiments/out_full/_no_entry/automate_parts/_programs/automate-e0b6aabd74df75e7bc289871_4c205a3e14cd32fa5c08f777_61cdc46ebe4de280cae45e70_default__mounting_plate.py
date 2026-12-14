import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, width=100, length=160, height=20, pin_d=10, pin_spacing=80, bevel=0.5):
    plate_t = height / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, length), plate_t), z=-plate_t)
    return add_pins(plate, pin_d, plate_t, pin_spacing, bevel)


def add_pins(plate, diameter, height, spacing, bevel):
    pin = s3d.extrude("pin", s3d.circle(diameter), height)
    s3d.chamfer(pin, bevel, edges="top")
    pins = s3d.at(pin, on=s3d.grid(1, 2, 0, spacing))
    return s3d.join(plate, pins)
