import math

import sand3d as s3d


def carriage_plate_alone():
    b0 = carriage_plate_body()
    return s3d.assembly("carriage_plate_alone", b0)


def carriage_plate_body():
    return s3d.group(
        "carriage_plate_body",
        s3d.transform(carriage_plate("carriage_plate"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def carriage_plate(name, w=100, d=90, t=3.18):
    plate = s3d.extrude(name, s3d.rect(w, d, r=4), t, both=True)
    s3d.hole(plate, 7.14, on=s3d.grid(2, 1, 70.4, 0).move(y=-30.1))
    s3d.hole(plate, 5.4, on=(-35.2, 30.1))
    s3d.hole(plate, 5.4, on=(35.2, 30.1))
    s3d.hole(plate, 9.53, on=(0, 0))
    return plate
