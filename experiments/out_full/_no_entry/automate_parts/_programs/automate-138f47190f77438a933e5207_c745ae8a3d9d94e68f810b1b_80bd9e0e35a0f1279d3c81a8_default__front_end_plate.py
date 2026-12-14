import math

import sand3d as s3d


def front_end_plate_alone():
    b0 = front_end_plate_body()
    return s3d.assembly("front_end_plate_alone", b0)


def front_end_plate_body():
    return s3d.group(
        "front_end_plate_body",
        s3d.transform(front_end_plate("front_end_plate"), x=0, y=0, z=100, rx=0, ry=0, rz=0),
    )


def front_end_plate(name, w=200, h=200, t=5):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h, r=25), t, both=True), ry=90)
    face = plate.face("+X")
    s3d.hole(plate, 55, on=face.move(y=5))
    s3d.hole(plate, 6, on=s3d.ring(8, 91, start=22.5, angle=315, on=face))
    return plate
