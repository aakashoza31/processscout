import math

import sand3d as s3d


def rounded_plate_alone():
    b0 = rounded_plate_body()
    return s3d.assembly("rounded_plate_alone", b0)


def rounded_plate_body():
    return s3d.group(
        "rounded_plate_body",
        s3d.transform(rounded_plate("rounded_plate"), x=0, y=0, z=260.35, rx=0, ry=0, rz=0),
    )


def rounded_plate(name, w=520.7, t=107.95, d=520.7):
    plate = s3d.extrude(name, s3d.rect(w, d, r=85), t, both=True)
    return s3d.at(plate, rx=90)
