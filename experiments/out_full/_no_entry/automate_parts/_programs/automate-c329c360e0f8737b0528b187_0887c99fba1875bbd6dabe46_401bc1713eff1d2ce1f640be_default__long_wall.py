import math

import sand3d as s3d


def long_wall_alone():
    b0 = long_wall_body()
    return s3d.assembly("long_wall_alone", b0)


def long_wall_body():
    return s3d.group(
        "long_wall_body",
        s3d.transform(long_wall("long_wall"), x=0, y=0, z=11.12, rx=0, ry=0, rz=0),
    )


def long_wall(name, length=152.4, thickness=3.175, height=22.23):
    wall = s3d.extrude(name, s3d.rect(length, thickness), height, both=True)
    return wall
