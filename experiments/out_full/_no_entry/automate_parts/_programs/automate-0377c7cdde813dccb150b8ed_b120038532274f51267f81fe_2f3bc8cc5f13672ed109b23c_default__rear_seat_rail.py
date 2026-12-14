import math

import sand3d as s3d


def rear_seat_rail_alone():
    b0 = rear_seat_rail_body()
    return s3d.assembly("rear_seat_rail_alone", b0)


def rear_seat_rail_body():
    return s3d.group(
        "rear_seat_rail_body",
        s3d.transform(rear_seat_rail("rear_seat_rail"), x=0, y=0, z=22.18, rx=0, ry=0, rz=0),
    )


def rear_seat_rail(name, length=436.78, thickness=5, height=44.36):
    rail = s3d.extrude(name, s3d.rect(length, thickness), height, both=True)
    return rail
