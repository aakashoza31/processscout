import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=72.7, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name, width=400, depth=200, overall_height=145.4, pin_d=20, pin_length=120, pin_pitch=100
):
    thickness = overall_height - pin_length
    plate_z = -overall_height / 2 + thickness / 2
    pin_base = -overall_height / 2 + thickness
    plate = s3d.at(
        s3d.extrude("plate", s3d.rect(width, depth, r=12), thickness, both=True), z=plate_z
    )
    pins = s3d.at(s3d.cylinder("pin", pin_d, pin_length), on=s3d.grid(3, 1, pin_pitch), z=pin_base)
    s3d.join(plate, pins)
    return plate
