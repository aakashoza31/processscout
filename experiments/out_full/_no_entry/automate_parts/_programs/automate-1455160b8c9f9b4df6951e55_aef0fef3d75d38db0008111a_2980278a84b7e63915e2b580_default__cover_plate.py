import math

import sand3d as s3d


def cover_plate_alone():
    b0 = cover_plate_body()
    return s3d.assembly("cover_plate_alone", b0)


def cover_plate_body():
    return s3d.group(
        "cover_plate_body",
        s3d.transform(cover_plate("cover_plate"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def cover_plate(name, w=100.82, d=50.82, t=5, hole_d=5):
    plate = s3d.extrude(name, s3d.rect(w, d, r=4), t, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, w - 10.82, d - 10.82))
    return plate
