import math

import sand3d as s3d


def shaft_support_plate_alone():
    b0 = shaft_support_plate_body()
    return s3d.assembly("shaft_support_plate_alone", b0)


def shaft_support_plate_body():
    return s3d.group(
        "shaft_support_plate_body",
        s3d.transform(shaft_support_plate("shaft_support_plate"), x=0, y=0, z=21, rx=0, ry=0, rz=0),
    )


def shaft_support_plate(
    name, length=324, thickness=15, height=42, bore_d=10, bore_depth=14, bore_x=-141
):
    plate = s3d.extrude(name, s3d.rect(length, height), thickness, both=True)
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, bore_d, depth=bore_depth, on=s3d.local(plate, bore_x, thickness / 2, 0, rx=-90))
    return plate
