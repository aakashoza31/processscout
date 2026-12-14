import math

import sand3d as s3d


def nema_17_mounting_plate_alone():
    b0 = nema_17_mounting_plate_body()
    return s3d.assembly("nema_17_mounting_plate_alone", b0)


def nema_17_mounting_plate_body():
    return s3d.group(
        "nema_17_mounting_plate_body",
        s3d.transform(
            nema_17_mounting_plate("nema_17_mounting_plate"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0
        ),
    )


def nema_17_mounting_plate(name, w=39.5, h=82, t=3):
    plate = s3d.extrude(name, s3d.rect(w, h, r=4), t, both=True)
    s3d.hole(plate, 25, on=[(0, 19.75)])
    s3d.hole(plate, 5.1, on=s3d.grid(3, 2, 10, 20).move(y=-22.8))
    s3d.hole(plate, 3.1, on=s3d.ring(4, 24, start=45, angle=190))
    return plate
