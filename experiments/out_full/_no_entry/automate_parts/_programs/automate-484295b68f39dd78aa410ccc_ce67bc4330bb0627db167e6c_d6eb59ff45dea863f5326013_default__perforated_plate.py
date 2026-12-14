import math

import sand3d as s3d


def perforated_plate_alone():
    b0 = perforated_plate_body()
    return s3d.assembly("perforated_plate_alone", b0)


def perforated_plate_body():
    return s3d.group(
        "perforated_plate_body",
        s3d.transform(perforated_plate("perforated_plate"), x=0, y=0, z=76.2, rx=0, ry=0, rz=0),
    )


def perforated_plate(
    name,
    w=146.05,
    t=12.7,
    h=152.4,
    large_d=60.32,
    radius=47.15,
    small_d=9.53,
    pitch=61.91,
    side_pitch=117.48,
):
    plate = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    plate = large_bores(plate, large_d, radius)
    plate = mounting_bores(plate, small_d, pitch, side_pitch)
    return s3d.at(plate, rx=90)


def large_bores(plate, diameter, radius):
    return s3d.hole(plate, diameter, on=s3d.ring(4, radius, start=45))


def mounting_bores(plate, diameter, pitch, side_pitch):
    plate = s3d.hole(plate, diameter, on=s3d.grid(1, 3, 0, pitch))
    return s3d.hole(plate, diameter, on=s3d.grid(2, 1, side_pitch))
