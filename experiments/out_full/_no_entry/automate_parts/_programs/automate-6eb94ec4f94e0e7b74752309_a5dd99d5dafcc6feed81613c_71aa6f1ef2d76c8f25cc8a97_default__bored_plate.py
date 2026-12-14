import math

import sand3d as s3d


def bored_plate_alone():
    b0 = bored_plate_body()
    return s3d.assembly("bored_plate_alone", b0)


def bored_plate_body():
    return s3d.group(
        "bored_plate_body",
        s3d.transform(bored_plate("bored_plate"), x=0, y=0, z=4.5, rx=0, ry=0, rz=0),
    )


def bored_plate(name, w=100, d=100, t=9, bore_d=25):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d)
    return plate
