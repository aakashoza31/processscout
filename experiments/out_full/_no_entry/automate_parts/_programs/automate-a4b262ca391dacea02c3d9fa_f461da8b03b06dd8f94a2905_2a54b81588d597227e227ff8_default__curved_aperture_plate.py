import math

import sand3d as s3d


def curved_aperture_plate_alone():
    b0 = curved_aperture_plate_body()
    return s3d.assembly("curved_aperture_plate_alone", b0)


def curved_aperture_plate_body():
    return s3d.group(
        "curved_aperture_plate_body",
        s3d.transform(
            curved_aperture_plate("curved_aperture_plate"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0
        ),
    )


def curved_aperture_plate(name, w=342.5, d=72, t=3):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, 51, on=s3d.grid(4, 1, 80))
    s3d.hole(plate, 10, on=s3d.grid(1, 3, 0, 17))
    bars = s3d.at(s3d.extrude("bridge", s3d.rect(51, 7), t, both=True), on=s3d.grid(4, 1, 80))
    hubs = s3d.at(s3d.cylinder("hub", 14, t), on=s3d.grid(4, 1, 80))
    s3d.join(plate, bars, hubs)
    return plate
