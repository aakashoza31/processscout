import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, width=100, depth=100, thickness=10, bore_diameter=33, pattern_radius=25):
    half = s3d.extrude(name, s3d.rect(width, depth), thickness / 2, taper=30)
    other_half = s3d.transform(s3d.copy(half), mirror="z")
    plate = s3d.join(half, other_half)
    s3d.hole(plate, bore_diameter, on=s3d.ring(4, pattern_radius))
    return plate
