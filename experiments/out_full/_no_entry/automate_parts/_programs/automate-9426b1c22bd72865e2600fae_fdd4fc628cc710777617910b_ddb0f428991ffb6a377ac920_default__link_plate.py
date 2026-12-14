import math

import sand3d as s3d


def link_plate_alone():
    b0 = link_plate_body()
    return s3d.assembly("link_plate_alone", b0)


def link_plate_body():
    return s3d.group(
        "link_plate_body",
        s3d.transform(link_plate("link_plate"), x=0, y=0, z=3.75, rx=0, ry=0, rz=0),
    )


def link_plate(name, length=20, thickness=1, height=7.5, bore_d=3.5, spacing=12.5):
    plate = s3d.extrude(name, s3d.rect(length, height), thickness)
    plate = s3d.at(plate, rx=90, y=thickness / 2)
    face = plate.face("+Y")
    s3d.hole(plate, bore_d, on=[face.move(x=-spacing / 2), face.move(x=spacing / 2)])
    return plate
