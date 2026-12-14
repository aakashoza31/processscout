import math

import sand3d as s3d


def bearing_plate_alone():
    b0 = bearing_plate_body()
    return s3d.assembly("bearing_plate_alone", b0)


def bearing_plate_body():
    return s3d.group(
        "bearing_plate_body",
        s3d.transform(bearing_plate("bearing_plate"), x=0, y=0, z=63.5, rx=0, ry=0, rz=0),
    )


def bearing_plate(name, width=127, thickness=25.4, bore_d=63.5):
    plate = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    bore = s3d.at(s3d.hole(plate, bore_d), rx=90)
    return plate
