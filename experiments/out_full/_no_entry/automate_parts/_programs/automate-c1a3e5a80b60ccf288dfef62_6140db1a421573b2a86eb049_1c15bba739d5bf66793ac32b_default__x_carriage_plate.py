import math

import sand3d as s3d


def x_carriage_plate_alone():
    b0 = x_carriage_plate_body()
    return s3d.assembly("x_carriage_plate_alone", b0)


def x_carriage_plate_body():
    return s3d.group(
        "x_carriage_plate_body",
        s3d.transform(x_carriage_plate("x_carriage_plate"), x=0, y=0, z=0.55, rx=0, ry=0, rz=0),
    )


def x_carriage_plate(name, width=60, height=74, thickness=1.1):
    plate = s3d.extrude(name, s3d.rect(width, height), thickness, both=True)
    s3d.hole(plate, 3.2, on=s3d.grid(2, 1, 30).move(y=34))
    s3d.hole(plate, 3.2, on=s3d.grid(2, 1, 30).move(y=-34))
    s3d.hole(plate, 3.2, on=s3d.grid(2, 1, 30).move(y=10))
    s3d.hole(plate, 4.2, on=s3d.grid(2, 1, 30).move(y=2))
    s3d.hole(plate, 3.2, on=s3d.grid(4, 1, 9).move(y=-11))
    return plate
