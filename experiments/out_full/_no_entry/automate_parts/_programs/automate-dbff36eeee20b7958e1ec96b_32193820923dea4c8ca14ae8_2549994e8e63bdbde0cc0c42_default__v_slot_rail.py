import math

import sand3d as s3d


def v_slot_rail_alone():
    b0 = v_slot_rail_body()
    return s3d.assembly("v_slot_rail_alone", b0)


def v_slot_rail_body():
    return s3d.group(
        "v_slot_rail_body",
        s3d.transform(v_slot_rail("v_slot_rail"), x=0, y=0, z=500, rx=0, ry=0, rz=0),
    )


def v_slot_rail(name, width=20, height=1000, bore_d=4.2):
    half = width / 2
    profile = s3d.poly(
        [
            (-half, -half),
            (-half, -6.5),
            (-8.2, -4.0),
            (-8.2, -7.0),
            (-6.0, -7.0),
            (-2.9, -3.9),
            (-2.9, 3.9),
            (-6.0, 7.0),
            (-8.2, 7.0),
            (-8.2, 4.0),
            (-half, 6.5),
            (-half, half),
            (-6.5, half),
            (-4.0, 8.2),
            (-7.0, 8.2),
            (-7.0, 6.0),
            (-3.9, 2.9),
            (3.9, 2.9),
            (7.0, 6.0),
            (7.0, 8.2),
            (4.0, 8.2),
            (6.5, half),
            (half, half),
            (half, 6.5),
            (8.2, 4.0),
            (8.2, 7.0),
            (6.0, 7.0),
            (2.9, 3.9),
            (2.9, -3.9),
            (6.0, -7.0),
            (8.2, -7.0),
            (8.2, -4.0),
            (half, -6.5),
            (half, -half),
            (6.5, -half),
            (4.0, -8.2),
            (7.0, -8.2),
            (7.0, -6.0),
            (3.9, -2.9),
            (-3.9, -2.9),
            (-7.0, -6.0),
            (-7.0, -8.2),
            (-4.0, -8.2),
            (-6.5, -half),
        ]
    )
    rail = s3d.extrude(name, profile, height, both=True)
    s3d.hole(rail, bore_d)
    return rail
