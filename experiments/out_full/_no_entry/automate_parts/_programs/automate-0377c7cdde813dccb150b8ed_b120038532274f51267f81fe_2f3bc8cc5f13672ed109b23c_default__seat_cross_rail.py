import math

import sand3d as s3d


def seat_cross_rail_alone():
    b0 = seat_cross_rail_body()
    return s3d.assembly("seat_cross_rail_alone", b0)


def seat_cross_rail_body():
    return s3d.group(
        "seat_cross_rail_body",
        s3d.transform(seat_cross_rail("seat_cross_rail"), x=0, y=0, z=17.46, rx=0, ry=0, rz=0),
    )


def seat_cross_rail(name, length=436.78, thickness=5, height=34.92):
    upper_h = height - 1.5
    rail = s3d.at(s3d.extrude(name, s3d.rect(length, thickness), upper_h, both=True), z=0.75)
    tab_w = length / 30
    tabs = s3d.at(
        s3d.extrude("lower_tabs", s3d.rect(tab_w, thickness), 1.5, both=True),
        on=s3d.grid(9, 1, length / 10),
        z=-height / 2 + 0.75,
    )
    s3d.join(rail, tabs)
    return rail
