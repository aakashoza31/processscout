import math

import sand3d as s3d


def upright_plate_alone():
    b0 = upright_plate_body()
    return s3d.assembly("upright_plate_alone", b0)


def upright_plate_body():
    return s3d.group(
        "upright_plate_body",
        s3d.transform(upright_plate("upright_plate"), x=0, y=0, z=49, rx=0, ry=0, rz=0),
    )


def upright_plate(
    name,
    width=440,
    thickness=18,
    height=98,
    step=18,
    land_width=60,
    pitch=100,
    end_margin=25,
    bore_d=50,
    bore_z=-6.05,
    relief_d=6,
):
    shoulder = height / 2 - step
    half = s3d.at(
        s3d.extrude(name, s3d.rect(width / 2, thickness), height - step, both=True),
        x=width / 4,
        z=-step / 2,
    )
    land_centre = width / 2 - end_margin - land_width / 2 - pitch / 2
    lands = s3d.at(
        s3d.extrude("lands", s3d.rect(land_width, thickness), step),
        on=s3d.grid(2, 1, pitch).move(x=land_centre, z=shoulder),
    )
    half = s3d.join(half, lands)
    half = bore_pair(half, bore_d, land_centre, bore_z, pitch)
    half = bore_pair(half, relief_d, land_centre - land_width / 2, shoulder, pitch)
    half = bore_pair(half, relief_d, land_centre + land_width / 2, shoulder, pitch)
    return s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))


def bore_pair(part, diameter, centre, elevation, pitch):
    frame = s3d.Frame((centre, 0, elevation), normal=(0, 1, 0))
    return s3d.hole(part, diameter, on=s3d.grid(2, 1, pitch, on=frame))
