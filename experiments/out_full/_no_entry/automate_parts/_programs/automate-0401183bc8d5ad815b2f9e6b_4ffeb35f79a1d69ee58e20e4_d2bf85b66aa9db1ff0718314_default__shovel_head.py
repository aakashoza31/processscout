import math

import sand3d as s3d


def shovel_head_alone():
    b0 = shovel_head_body()
    return s3d.assembly("shovel_head_alone", b0)


def shovel_head_body():
    return s3d.group(
        "shovel_head_body",
        s3d.transform(shovel_head("shovel_head"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def shovel_head(name, width=221.38, depth=107.94, thickness=30, shaft_d=10, shaft_length=124.13):
    blade_width = width - shaft_length
    blade = s3d.extrude(name, s3d.rect(blade_width, depth), thickness, both=True)
    blade = s3d.at(blade, x=shaft_length / 2)
    shaft = s3d.extrude(name + "_shaft", s3d.circle(shaft_d), shaft_length, both=True)
    shaft = s3d.at(shaft, x=-48.62, ry=90)
    return s3d.join(blade, shaft)
