import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=190, d=100, t=6.35, bore_d=13, second_d=13.05, pitch=63.5):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=(0, 0))
    s3d.hole(plate, second_d, on=(-pitch, 0))
    return plate
