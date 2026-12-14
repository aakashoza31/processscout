import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, width=150, depth=150, thickness=25, bore_d=20):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    s3d.hole(plate, bore_d)
    return plate
