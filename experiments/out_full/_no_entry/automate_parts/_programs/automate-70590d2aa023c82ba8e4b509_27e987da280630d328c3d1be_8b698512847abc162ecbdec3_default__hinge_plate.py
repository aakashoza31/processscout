import math

import sand3d as s3d


def hinge_plate_alone():
    b0 = hinge_plate_body()
    return s3d.assembly("hinge_plate_alone", b0)


def hinge_plate_body():
    return s3d.group(
        "hinge_plate_body",
        s3d.transform(hinge_plate("hinge_plate"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def hinge_plate(name, w=50, d=10, h=30, bore_d=10):
    plate = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(plate, bore_d, on=s3d.local(plate, x=-10, y=0, z=0, rx=90))
    return plate
