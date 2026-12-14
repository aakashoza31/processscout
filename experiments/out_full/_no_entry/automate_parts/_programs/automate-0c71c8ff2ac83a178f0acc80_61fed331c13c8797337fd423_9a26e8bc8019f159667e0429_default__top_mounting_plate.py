import math

import sand3d as s3d


def top_mounting_plate_alone():
    b0 = top_mounting_plate_body()
    return s3d.assembly("top_mounting_plate_alone", b0)


def top_mounting_plate_body():
    return s3d.group(
        "top_mounting_plate_body",
        s3d.transform(top_mounting_plate("top_mounting_plate"), x=0, y=0, z=1.06, rx=0, ry=0, rz=0),
    )


def top_mounting_plate(name, w=99.95, d=99.95, t=2.13, bore_d=21.84):
    plate = s3d.extrude(name, s3d.rect(w, d, r=t * 2), t, both=True)
    s3d.hole(plate, bore_d)
    s3d.hole(plate, 4.5, on=s3d.grid(2, 1, w - 2 * (t * 2 + 4.5)))
    return plate
