import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, width=76.2, thickness=4.76, bore_d=12.7, pitch=38.1):
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, width), thickness, both=True), rx=90)
    s3d.hole(plate, bore_d, on=s3d.grid(2, 2, pitch, pitch, on=plate.face("+Y")))
    return plate
