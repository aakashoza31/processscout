import math

import sand3d as s3d


def base_plate_alone():
    b0 = base_plate_body()
    return s3d.assembly("base_plate_alone", b0)


def base_plate_body():
    return s3d.group(
        "base_plate_body",
        s3d.transform(base_plate("base_plate"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def base_plate(name, across=500, depth=433.01, thickness=15):
    radius = across / 2
    profile = s3d.polygon(6, radius * 2)
    plate = s3d.extrude(name, profile, thickness, both=True)
    return plate
