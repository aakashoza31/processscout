import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=116.93, rx=0, ry=0, rz=0),
    )


def mounting_bracket(name, w=220.26, t=19.05, h=233.86):
    sx = w / 210
    sz = h / 224
    outline = s3d.poly(
        [
            (-105 * sx, -89 * sz),
            (-77 * sx, -112 * sz),
            (100 * sx, -43 * sz),
            (105 * sx, -7 * sz),
            (-43 * sx, 112 * sz),
            (-77 * sx, 99 * sz),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    s3d.hole(plate, 76.2, on=(-16.87, -6.94))
    s3d.hole(
        plate,
        9.53,
        on=[(-72.36, -76.39), (52.19, -17.42), (71.03, -20.28), (-42.32, 58.1), (-49.27, 75.84)],
    )
    return s3d.at(plate, rx=90)
