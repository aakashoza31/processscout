import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=2.63, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name, width=105.78, depth=88.4, thickness=2.57, opening=58.42, pin_d=5.38, pin_h=2.71
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, depth), thickness, both=True), z=-1.35)
    window = s3d.at(
        s3d.extrude("window", s3d.rect(opening, opening), thickness + 2, both=True), z=-1.35
    )
    plate = s3d.cut(plate, window)
    pins = s3d.at(s3d.cylinder("pin", pin_d, pin_h), z=-0.065)
    frames = [
        s3d.local(plate, 0, 38.02),
        s3d.local(plate, 0, -38.02),
        s3d.local(plate, -33.02, 0),
        s3d.local(plate, 33.02, 0),
        s3d.local(plate, -32, 32),
        s3d.local(plate, 32, -32),
    ]
    pins = s3d.at(pins, on=frames)
    s3d.join(plate, pins)
    return plate
