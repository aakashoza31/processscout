import math

import sand3d as s3d


def lever_plate_alone():
    b0 = lever_plate_body()
    return s3d.assembly("lever_plate_alone", b0)


def lever_plate_body():
    return s3d.group(
        "lever_plate_body",
        s3d.transform(lever_plate("lever_plate"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def lever_plate(name, w=200, t=10, h=50, bore_d=12, bore_x=80):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    s3d.hole(plate, bore_d, on=s3d.local(plate, x=bore_x, rx=90))
    return plate
