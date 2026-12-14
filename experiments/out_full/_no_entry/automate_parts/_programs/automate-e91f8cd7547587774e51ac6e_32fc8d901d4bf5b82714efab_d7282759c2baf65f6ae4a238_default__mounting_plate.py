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


def mounting_plate(name, w=127, d=101.6, t=25.4):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, 12.7, on=[s3d.local(plate, -45.14, 0), s3d.local(plate, 10.6, 33.26)])
    return plate
