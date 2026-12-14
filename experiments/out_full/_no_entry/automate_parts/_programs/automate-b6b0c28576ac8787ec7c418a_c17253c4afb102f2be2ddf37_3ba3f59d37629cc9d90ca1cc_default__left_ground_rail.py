import math

import sand3d as s3d


def left_ground_rail_alone():
    b0 = left_ground_rail_body()
    return s3d.assembly("left_ground_rail_alone", b0)


def left_ground_rail_body():
    return s3d.group(
        "left_ground_rail_body",
        s3d.transform(left_ground_rail("left_ground_rail"), x=0, y=0, z=53.18, rx=0, ry=0, rz=0),
    )


def left_ground_rail(name, width=76.2, length=2133.6, height=106.36, tube_d=48.26, bore_d=40.89):
    sheet_t = height - 101.6
    rail = s3d.at(
        s3d.extrude(name, s3d.rect(width, length), sheet_t, both=True), z=-height / 2 + sheet_t / 2
    )
    tube = s3d.at(
        s3d.tube(name + "_tube", tube_d, bore_d, 101.6),
        y=length / 2 - 38.1,
        z=-height / 2 + sheet_t,
    )
    s3d.join(rail, tube)
    return rail
