import math

import sand3d as s3d


def base_plate_alone():
    b0 = base_plate_body()
    return s3d.assembly("base_plate_alone", b0)


def base_plate_body():
    return s3d.group(
        "base_plate_body",
        s3d.transform(base_plate("base_plate"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def base_plate(name, w=50, d=35, t=4):
    plate = s3d.extrude(name, s3d.rect(w, d, r=2), t, both=True)
    cavity = s3d.extrude("cavity", s3d.rect(w - 6, d - 6), t / 2)
    plate = s3d.cut(plate, cavity)
    s3d.hole(plate, 5, on=s3d.grid(2, 2, w - 7, d - 7))
    return plate
