import math

import sand3d as s3d


def four_bore_plate_alone():
    b0 = four_bore_plate_body()
    return s3d.assembly("four_bore_plate_alone", b0)


def four_bore_plate_body():
    return s3d.group(
        "four_bore_plate_body",
        s3d.transform(four_bore_plate("four_bore_plate"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0),
    )


def four_bore_plate(name, w=330.5, d=60, t=3, bore_d=53, pitch=81.83, small_d=7.5):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=s3d.grid(4, 1, pitch, 0))
    s3d.hole(plate, small_d, on=s3d.grid(1, 3, 0, 17))
    return plate
