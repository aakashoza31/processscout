import math

import sand3d as s3d


def perforated_plate_alone():
    b0 = perforated_plate_body()
    return s3d.assembly("perforated_plate_alone", b0)


def perforated_plate_body():
    return s3d.group(
        "perforated_plate_body",
        s3d.transform(perforated_plate("perforated_plate"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def perforated_plate(name, w=76.2, d=76.2, t=6.35):
    plate = s3d.extrude(name, s3d.rect(w, d, r=5), t, both=True)
    s3d.hole(plate, 11.04, on=s3d.ring(4, 46.08, angle=100))
    s3d.hole(
        plate,
        9.53,
        on=[
            (0, 0),
            (0, 17.96),
            (0, -17.96),
            (-17.96, 0),
            (17.96, 0),
            (-12.7, 12.7),
            (12.7, 12.7),
            (-12.7, -12.7),
            (12.7, -12.7),
            (-17.96, 17.96),
            (17.96, 17.96),
            (-17.96, -17.96),
        ],
    )
    s3d.hole(
        plate,
        3.17,
        on=[
            (6.35, 31.75),
            (28.57, 34.92),
            (-28.57, -34.92),
            (28.57, -34.92),
            (-28.57, 34.92),
            (-6.35, 31.75),
            (-34.92, -28.57),
            (34.92, 28.58),
            (31.75, -6.35),
            (31.75, 6.35),
            (34.92, -28.57),
            (-34.92, 28.58),
            (-31.75, -6.35),
            (-31.75, 6.35),
            (-6.35, -31.75),
            (6.35, -31.75),
        ],
    )
    return plate
