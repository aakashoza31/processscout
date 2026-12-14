import math

import sand3d as s3d


def end_plate_alone():
    b0 = end_plate_body()
    return s3d.assembly("end_plate_alone", b0)


def end_plate_body():
    return s3d.group(
        "end_plate_body",
        s3d.transform(end_plate("end_plate"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def end_plate(name, width=50, depth=50, thickness=2):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness)
    return s3d.at(plate, z=-1)
