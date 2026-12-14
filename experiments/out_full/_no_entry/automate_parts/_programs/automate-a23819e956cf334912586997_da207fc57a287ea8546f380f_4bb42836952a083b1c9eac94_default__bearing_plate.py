import math

import sand3d as s3d


def bearing_plate_alone():
    b0 = bearing_plate_body()
    return s3d.assembly("bearing_plate_alone", b0)


def bearing_plate_body():
    return s3d.group(
        "bearing_plate_body",
        s3d.transform(bearing_plate("bearing_plate"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def bearing_plate(name, width=101.6, thickness=6.35, bore_d=9.53):
    plate = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    plate = s3d.transform(plate, rx=90)
    s3d.hole(plate, bore_d, on=s3d.local(plate, rx=90))
    return plate
