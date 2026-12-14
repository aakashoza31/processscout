import math

import sand3d as s3d


def pivot_plate_alone():
    b0 = pivot_plate_body()
    return s3d.assembly("pivot_plate_alone", b0)


def pivot_plate_body():
    return s3d.group(
        "pivot_plate_body",
        s3d.transform(pivot_plate("pivot_plate"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def pivot_plate(name, w=31.75, d=12.7, t=3.18, bore_d=8.26, bore_x=-6.35):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, depth=t, on=(bore_x, 0))
    return plate
