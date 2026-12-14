import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=1524, d=889, t=50.8, bore_d=76.2):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    holes = s3d.grid(2, 2, w - 2 * 114, d - 2 * 101)
    s3d.hole(plate, bore_d, depth=t / 2, on=holes)
    return plate
