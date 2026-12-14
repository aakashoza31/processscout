import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name, w=151.13, t=19.05, h=76.2, bore_d=25.4, opening=25.4, bore_x=-45.98, opening_x=28.49
):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    s3d.hole(plate, bore_d, on=s3d.local(plate, x=bore_x, z=0, rx=90))
    window = s3d.at(
        s3d.extrude("window", s3d.rect(opening, opening), t + 2, both=True),
        x=opening_x + opening / 2,
        z=0,
        rx=90,
    )
    s3d.cut(plate, window)
    return plate
