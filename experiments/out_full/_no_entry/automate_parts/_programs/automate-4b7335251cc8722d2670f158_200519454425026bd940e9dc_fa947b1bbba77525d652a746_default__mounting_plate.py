import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=55, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, width=50, thickness=10, height=110, rear_radius=9.655):
    plate = s3d.extrude(name, s3d.rect(width, height), thickness, both=True)
    plate = round_rear(plate, rear_radius)
    return s3d.at(plate, rx=90, y=-0.7766)


def round_rear(plate, radius):
    return s3d.fillet(plate, radius, edges="top")
