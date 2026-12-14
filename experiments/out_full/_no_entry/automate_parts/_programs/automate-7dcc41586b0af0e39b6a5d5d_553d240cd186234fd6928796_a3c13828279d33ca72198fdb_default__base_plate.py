import math

import sand3d as s3d


def base_plate_alone():
    b0 = base_plate_body()
    return s3d.assembly("base_plate_alone", b0)


def base_plate_body():
    return s3d.group(
        "base_plate_body",
        s3d.transform(base_plate("base_plate"), x=0, y=0, z=76.2, rx=0, ry=0, rz=0),
    )


def base_plate(name, w=711.2, d=812.8, t=152.4, bore_d=50.8, bore_y=209.55):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    bore(plate, bore_d, bore_y)
    return plate


def bore(plate, d, y):
    s3d.hole(plate, d, on=(0, y))
