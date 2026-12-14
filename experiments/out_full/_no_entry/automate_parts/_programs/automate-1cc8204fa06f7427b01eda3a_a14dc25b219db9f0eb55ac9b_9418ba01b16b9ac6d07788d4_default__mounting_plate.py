import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, length=180, width=80, thickness=20, bore_d=16):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(plate, bore_d, on=[(-30, -24), (-30, 24)])
    return plate
