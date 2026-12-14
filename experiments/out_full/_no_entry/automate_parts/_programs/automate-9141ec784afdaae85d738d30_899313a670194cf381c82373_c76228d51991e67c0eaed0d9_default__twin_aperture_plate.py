import math

import sand3d as s3d


def twin_aperture_plate_alone():
    b0 = twin_aperture_plate_body()
    return s3d.assembly("twin_aperture_plate_alone", b0)


def twin_aperture_plate_body():
    return s3d.group(
        "twin_aperture_plate_body",
        s3d.transform(twin_aperture_plate("twin_aperture_plate"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def twin_aperture_plate(name, w=75.51, length=209.88, t=10, bore_d=50, pitch=93.92):
    plate = s3d.extrude(name, s3d.rect(w, length), t, both=True)
    s3d.hole(plate, bore_d, on=s3d.grid(1, 2, 0, pitch))
    return plate
