import math

import sand3d as s3d


def long_wall_alone():
    b0 = long_wall_body()
    return s3d.assembly("long_wall_alone", b0)


def long_wall_body():
    return s3d.group(
        "long_wall_body",
        s3d.transform(long_wall("long_wall"), x=0, y=0, z=36.5, rx=0, ry=0, rz=0),
    )


def long_wall(name, length=100, thickness=12, height=73):
    half = length / 2
    half_thick = thickness / 2
    bevel = thickness
    outline = s3d.poly(
        [
            (-half, -half_thick),
            (half, -half_thick),
            (half - bevel, half_thick),
            (-half + bevel, half_thick),
        ]
    )
    wall = s3d.extrude(name, outline, height)
    return s3d.at(wall, z=-height / 2)
