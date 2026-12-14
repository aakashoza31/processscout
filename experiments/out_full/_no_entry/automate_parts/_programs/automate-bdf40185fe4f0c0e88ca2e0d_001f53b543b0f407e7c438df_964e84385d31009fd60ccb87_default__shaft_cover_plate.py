import math

import sand3d as s3d


def shaft_cover_plate_alone():
    b0 = shaft_cover_plate_body()
    return s3d.assembly("shaft_cover_plate_alone", b0)


def shaft_cover_plate_body():
    return s3d.group(
        "shaft_cover_plate_body",
        s3d.transform(shaft_cover_plate("shaft_cover_plate"), x=0, y=0, z=22.23, rx=0, ry=0, rz=0),
    )


def shaft_cover_plate(name, width=44.45, thickness=3.18, bore_d=9.53):
    plate = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, bore_d, on=s3d.local(plate, rx=90), depth=thickness)
    return plate
