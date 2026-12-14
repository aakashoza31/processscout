import math

import sand3d as s3d


def mounting_shelf_alone():
    b0 = mounting_shelf_body()
    return s3d.assembly("mounting_shelf_alone", b0)


def mounting_shelf_body():
    return s3d.group(
        "mounting_shelf_body",
        s3d.transform(mounting_shelf("mounting_shelf"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def mounting_shelf(name, w=86, d=50, t=6, bore_d=3, bore_length=14, pitch=23):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, depth=bore_length, on=s3d.grid(3, 1, pitch, 0).turn(rx=90))
    return plate
