import math

import sand3d as s3d


def base_plate_alone():
    b0 = base_plate_body()
    return s3d.assembly("base_plate_alone", b0)


def base_plate_body():
    return s3d.group(
        "base_plate_body",
        s3d.transform(base_plate("base_plate"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def base_plate(
    name,
    width=110,
    depth=110,
    thickness=4,
    bore_d=14,
    pitch_radius=45.25,
    slot_width=4,
    slot_length=26,
    slot_pitch=12,
):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    s3d.hole(plate, bore_d, depth=thickness, on=s3d.ring(4, pitch_radius, start=45))
    s3d.pocket(
        plate,
        s3d.rect(slot_width, slot_length),
        depth=thickness,
        on=s3d.grid(2, 1, slot_pitch).move(z=thickness / 2),
    )
    return plate
