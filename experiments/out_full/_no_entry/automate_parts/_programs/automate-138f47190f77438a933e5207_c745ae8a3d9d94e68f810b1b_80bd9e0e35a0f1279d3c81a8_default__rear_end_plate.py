import math

import sand3d as s3d


def rear_end_plate_alone():
    b0 = rear_end_plate_body()
    return s3d.assembly("rear_end_plate_alone", b0)


def rear_end_plate_body():
    return s3d.group(
        "rear_end_plate_body",
        s3d.transform(rear_end_plate("rear_end_plate"), x=0, y=0, z=100, rx=0, ry=0, rz=0),
    )


def rear_end_plate(name, side=200, thickness=5, bore_d=55, corner=25):
    plate = s3d.extrude(name, s3d.rect(side, side, r=corner), thickness, both=True)
    plate = s3d.at(plate, ry=90)
    s3d.hole(plate, bore_d, on=s3d.Frame((0, 0, 5), normal=(1, 0, 0), up=(0, 0, 1)))
    holes = [
        (-92.5, -42.5),
        (-92.5, 42.5),
        (92.5, -42.5),
        (92.5, 42.5),
        (-42.5, 92.5),
        (42.5, 92.5),
        (-42.5, -92.5),
        (42.5, -92.5),
    ]
    for y, z in holes:
        s3d.hole(plate, 7, on=s3d.Frame((0, y, z), normal=(1, 0, 0), up=(0, 0, 1)))
    return plate
