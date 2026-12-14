import math

import sand3d as s3d


def end_plate_alone():
    b0 = end_plate_body()
    return s3d.assembly("end_plate_alone", b0)


def end_plate_body():
    return s3d.group(
        "end_plate_body",
        s3d.transform(end_plate("end_plate"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def end_plate(name, length=101.6, thickness=5.08, height=25.4, bore_d=2.54, bore_spacing=76.2):
    plate = s3d.extrude(name, s3d.rect(length, height), thickness, both=True)
    s3d.hole(plate, bore_d, on=s3d.grid(2, 1, bore_spacing, 0))
    return s3d.at(plate, rx=90)
