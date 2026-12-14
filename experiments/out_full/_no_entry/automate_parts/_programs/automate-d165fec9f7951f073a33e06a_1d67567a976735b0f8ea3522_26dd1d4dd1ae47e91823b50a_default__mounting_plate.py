import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, d=228.56, t=12.7, hole_d=12.7):
    plate = s3d.extrude(name, s3d.circle(d), t, both=True)
    s3d.hole(plate, hole_d, on=[(17.36, 87.21), (87.21, 17.36), (49.41, -73.9), (-73.9, 49.41)])
    return plate
