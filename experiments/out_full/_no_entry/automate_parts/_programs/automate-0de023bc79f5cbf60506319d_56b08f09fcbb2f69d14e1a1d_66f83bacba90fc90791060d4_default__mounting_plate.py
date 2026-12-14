import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name, width=76.2, depth=72.05, thickness=25.4, corner=5.93, bore=6.35, rounding=3.175
):
    plate = s3d.extrude(name, s3d.rect(width, depth, chamfer=corner), thickness, both=True)
    s3d.fillet(plate, rounding, edges="top")
    plate = s3d.at(plate, rz=-30)
    return mounting_bore(plate, bore, -19.61, 29.6, rounding)


def mounting_bore(plate, diameter, x, y, rounding):
    s3d.hole(plate, diameter, on=(x, y))
    return plate
