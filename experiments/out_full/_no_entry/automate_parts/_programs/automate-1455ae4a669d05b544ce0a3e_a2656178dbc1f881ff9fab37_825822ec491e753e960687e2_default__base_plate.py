import math

import sand3d as s3d


def base_plate_alone():
    b0 = base_plate_body()
    return s3d.assembly("base_plate_alone", b0)


def base_plate_body():
    return s3d.group(
        "base_plate_body",
        s3d.transform(base_plate("base_plate"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def base_plate(name, width=150, depth=150, thickness=10, bore_d=12):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    s3d.hole(plate, bore_d, on=s3d.grid(2, 2, 78, 112).move(x=11.5))
    return plate
