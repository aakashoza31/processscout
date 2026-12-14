import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=100, t=10, h=40, bore_d=20, bore_x=-30):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    s3d.hole(plate, bore_d, on=s3d.local(plate, x=bore_x, y=0, z=0, rx=90))
    return plate
