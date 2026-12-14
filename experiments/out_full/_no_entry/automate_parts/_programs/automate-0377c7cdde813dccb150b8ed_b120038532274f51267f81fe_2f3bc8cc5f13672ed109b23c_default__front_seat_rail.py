import math

import sand3d as s3d


def front_seat_rail_alone():
    b0 = front_seat_rail_body()
    return s3d.assembly("front_seat_rail_alone", b0)


def front_seat_rail_body():
    return s3d.group(
        "front_seat_rail_body",
        s3d.transform(front_seat_rail("front_seat_rail"), x=0, y=0, z=16.71, rx=0, ry=0, rz=0),
    )


def front_seat_rail(name, length=439.78, thickness=5, height=33.42):
    rail = s3d.extrude(name, s3d.rect(length, thickness), height, both=True)
    return rail
