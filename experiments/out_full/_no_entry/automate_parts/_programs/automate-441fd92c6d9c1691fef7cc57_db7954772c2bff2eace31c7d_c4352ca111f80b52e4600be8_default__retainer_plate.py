import math

import sand3d as s3d


def retainer_plate_alone():
    b0 = retainer_plate_body()
    return s3d.assembly("retainer_plate_alone", b0)


def retainer_plate_body():
    return s3d.group(
        "retainer_plate_body",
        s3d.transform(retainer_plate("retainer_plate"), x=0, y=0, z=0.9, rx=0, ry=0, rz=0),
    )


def retainer_plate(name, length=42.5, width=11.5, thickness=1.0):
    plate = s3d.at(s3d.extrude(name, s3d.rect(length, width, r=1), thickness), z=-0.9)
    s3d.hole(plate, 8.73, on=s3d.grid(3, 1, 15.24))
    s3d.hole(plate, 2.5, depth=0.9, on=s3d.grid(2, 1, 15.24))
    pin = s3d.cylinder("pin", 0.8, 0.8)
    pins = s3d.at(pin, x=-20.36, y=5, z=0.1)
    pins = s3d.join(
        pins,
        s3d.at(s3d.copy(pin), x=20.36, y=5, z=0.1),
        s3d.at(s3d.copy(pin), x=7.62, y=-5, z=0.1),
        s3d.at(s3d.copy(pin), x=7.62, y=5, z=0.1),
        s3d.at(s3d.copy(pin), x=-20.36, y=-5, z=0.1),
        s3d.at(s3d.copy(pin), x=-7.62, y=5, z=0.1),
        s3d.at(s3d.copy(pin), x=20.36, y=-5, z=0.1),
        s3d.at(s3d.copy(pin), x=-7.62, y=-5, z=0.1),
    )
    s3d.join(plate, pins)
    return plate
