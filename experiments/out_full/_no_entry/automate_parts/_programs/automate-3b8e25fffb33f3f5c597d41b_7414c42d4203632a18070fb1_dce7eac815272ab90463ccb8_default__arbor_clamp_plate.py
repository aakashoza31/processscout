import math

import sand3d as s3d


def arbor_clamp_plate_alone():
    b0 = arbor_clamp_plate_body()
    return s3d.assembly("arbor_clamp_plate_alone", b0)


def arbor_clamp_plate_body():
    return s3d.group(
        "arbor_clamp_plate_body",
        s3d.transform(arbor_clamp_plate("arbor_clamp_plate"), x=0, y=0, z=116.5, rx=0, ry=0, rz=0),
    )


def arbor_clamp_plate(name, diameter=233, thickness=10, bore=28, hole_d=8):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    plate = s3d.hole(plate, bore)
    add_holes(plate, hole_d)
    return s3d.at(plate, rx=90)


def add_holes(plate, d):
    s3d.hole(plate, d, on=(0, -35))
    s3d.hole(plate, d, on=(-86.6, -50))
    s3d.hole(plate, d, on=(86.6, -50))
    s3d.hole(plate, d, on=(30.31, 17.5))
    s3d.hole(plate, d, on=(-30.31, 17.5))
    s3d.hole(plate, d, on=(0, 100))
