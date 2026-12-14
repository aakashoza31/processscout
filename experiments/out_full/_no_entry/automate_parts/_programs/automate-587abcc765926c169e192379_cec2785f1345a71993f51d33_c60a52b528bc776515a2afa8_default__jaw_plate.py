import math

import sand3d as s3d


def jaw_plate_alone():
    b0 = jaw_plate_body()
    return s3d.assembly("jaw_plate_alone", b0)


def jaw_plate_body():
    return s3d.group(
        "jaw_plate_body",
        s3d.transform(jaw_plate("jaw_plate"), x=0, y=0, z=44.45, rx=0, ry=0, rz=0),
    )


def jaw_plate(name, thickness=4.76, width=76.2, height=88.9, bore_d=12.7, bore_y=12.7):
    plate = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    s3d.hole(plate, bore_d, on=s3d.local(plate, 0, bore_y, 0, ry=90))
    return plate
