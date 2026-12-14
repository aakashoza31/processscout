import math

import sand3d as s3d


def perforated_plate_alone():
    b0 = perforated_plate_body()
    return s3d.assembly("perforated_plate_alone", b0)


def perforated_plate_body():
    return s3d.group(
        "perforated_plate_body",
        s3d.transform(perforated_plate("perforated_plate"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def perforated_plate(name, width=50.8, length=127, thick=12.7, opening=8.8):
    plate = s3d.extrude(name, s3d.rect(width, length, r=4), thick, both=True)
    positions = [
        (-14, 16),
        (3, 16),
        (14, 15),
        (-16, 3),
        (0, 3),
        (14, 4),
        (-18, -14),
        (-2, -14),
        (14, -14),
        (0, -30),
    ]
    for x, y in positions:
        tool = s3d.extrude("opening", s3d.rect(opening, opening), thick + 2)
        tool = s3d.at(tool, x=x, y=y, z=-thick / 2 - 1)
        s3d.cut(plate, tool)
    return plate
