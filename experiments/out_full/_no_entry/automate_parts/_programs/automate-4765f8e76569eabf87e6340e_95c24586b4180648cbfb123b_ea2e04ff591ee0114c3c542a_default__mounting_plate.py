import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=88.9, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=177.8, t=6.35, hole_d=6.35, pitch=107.95):
    plate = s3d.extrude(name, s3d.rect(w, w), t, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, pitch, pitch))
    s3d.at(plate, rx=90)
    return plate
