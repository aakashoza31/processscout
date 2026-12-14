import math

import sand3d as s3d


def backing_plate_alone():
    b0 = backing_plate_body()
    return s3d.assembly("backing_plate_alone", b0)


def backing_plate_body():
    return s3d.group(
        "backing_plate_body",
        s3d.transform(backing_plate("backing_plate"), x=0, y=0, z=444.5, rx=0, ry=0, rz=0),
    )


def backing_plate(name, w=1144.45, t=12.7, h=889, notch_w=609.6, notch_h=69.85, hole_d=50.8):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h), t, both=True), rx=90)
    notch = s3d.at(
        s3d.extrude("notch", s3d.rect(notch_w, notch_h), t * 2, both=True),
        rx=90,
        z=-h / 2 + notch_h / 2,
    )
    plate = s3d.cut(plate, notch)
    s3d.hole(plate, hole_d, on=s3d.bbox(plate, "+Y"))
    return plate
