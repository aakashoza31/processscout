import math

import sand3d as s3d


def large_bore_plate_alone():
    b0 = large_bore_plate_body()
    return s3d.assembly("large_bore_plate_alone", b0)


def large_bore_plate_body():
    return s3d.group(
        "large_bore_plate_body",
        s3d.transform(large_bore_plate("large_bore_plate"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0),
    )


def large_bore_plate(name, w=342.5, d=72, t=3, bore_d=51, pitch=81.25, small_d=10):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=s3d.grid(4, 1, pitch))
    s3d.hole(plate, small_d, on=s3d.grid(1, 3, 0, 17))
    return plate
