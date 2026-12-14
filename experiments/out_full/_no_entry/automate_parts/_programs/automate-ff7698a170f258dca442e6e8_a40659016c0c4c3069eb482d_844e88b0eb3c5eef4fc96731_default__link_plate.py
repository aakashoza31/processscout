import math

import sand3d as s3d


def link_plate_alone():
    b0 = link_plate_body()
    return s3d.assembly("link_plate_alone", b0)


def link_plate_body():
    return s3d.group(
        "link_plate_body",
        s3d.transform(link_plate("link_plate"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def link_plate(name, length=30, width=10, thickness=5, bore_d=6):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(plate, bore_d, on=[(-10.59, 0, 0), (10.86, 0, 0)])
    return plate
