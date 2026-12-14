import math

import sand3d as s3d


def end_wall_alone():
    b0 = end_wall_body()
    return s3d.assembly("end_wall_alone", b0)


def end_wall_body():
    return s3d.group(
        "end_wall_body",
        s3d.transform(end_wall("end_wall"), x=0, y=0, z=11.12, rx=0, ry=0, rz=0),
    )


def end_wall(name, thickness=3.18, length=50.8, height=22.23):
    plate = s3d.extrude(name, s3d.rect(length, height), thickness, both=True)
    plate = s3d.at(plate, rx=90, rz=90)
    return plate
