import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=152.4, d=152.4, t=25.4, bore_d=30.48):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=s3d.grid(3, 3, w * 0.3, d * 0.3))
    return plate
