import math

import sand3d as s3d


def square_cover_plate_alone():
    b0 = square_cover_plate_body()
    return s3d.assembly("square_cover_plate_alone", b0)


def square_cover_plate_body():
    return s3d.group(
        "square_cover_plate_body",
        s3d.transform(square_cover_plate("square_cover_plate"), x=0, y=0, z=0.75, rx=0, ry=0, rz=0),
    )


def square_cover_plate(name):
    plate = s3d.extrude(name, s3d.rect(70.56, 70.55), 1.5, both=True)
    s3d.hole(plate, 37, on=(0.01, 0))
    return plate
