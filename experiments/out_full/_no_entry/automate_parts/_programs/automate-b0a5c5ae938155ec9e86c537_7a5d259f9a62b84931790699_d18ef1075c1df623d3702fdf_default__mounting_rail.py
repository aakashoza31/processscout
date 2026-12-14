import math

import sand3d as s3d


def mounting_rail_alone():
    b0 = mounting_rail_body()
    return s3d.assembly("mounting_rail_alone", b0)


def mounting_rail_body():
    return s3d.group(
        "mounting_rail_body",
        s3d.transform(mounting_rail("mounting_rail"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def mounting_rail(name, w=60.16, length=210.3, t=6.35):
    plate = s3d.extrude(name, s3d.rect(w, length, r=8), t, both=True)
    s3d.hole(
        plate,
        5.2,
        on=[
            (-19.92, 99.15),
            (22.58, 99.15),
            (17.98, 81.65),
            (-22.02, 81.65),
            (-2.42, 99.15),
            (17.98, 16.65),
            (-22.02, 16.65),
        ],
    )
    s3d.hole(
        plate,
        8.2,
        on=[
            (-4.37, -48),
            (-9.37, -9.9),
            (-4.37, -9.9),
            (-9.37, -48),
            (-19.93, -86.1),
            (19.74, -86.1),
        ],
    )
    s3d.hole(plate, 36, on=[(30.09, -12.09), (29.93, -49.13)])
    return plate
