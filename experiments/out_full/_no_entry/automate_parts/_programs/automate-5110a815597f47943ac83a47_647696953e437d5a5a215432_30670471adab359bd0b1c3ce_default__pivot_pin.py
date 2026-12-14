import math

import sand3d as s3d


def pivot_pin_alone():
    b0 = pivot_pin_body()
    return s3d.assembly("pivot_pin_alone", b0)


def pivot_pin_body():
    return s3d.group(
        "pivot_pin_body",
        s3d.transform(pivot_pin("pivot_pin"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def pivot_pin(name, diameter=3.4, length=10):
    bevel_height = (diameter - (diameter - 1)) / 2
    shaft_length = length - 2 * bevel_height
    shaft = s3d.at(s3d.extrude(name, s3d.circle(diameter), shaft_length), z=bevel_height)
    end = pin_chamfer(name + "_end", diameter, diameter - 1, bevel_height)
    lower = s3d.at(s3d.copy(end), z=0)
    upper = s3d.at(end, z=length - bevel_height)
    s3d.join(shaft, lower, upper)
    return s3d.transform(shaft, z=-length / 2)


def pin_chamfer(name, large_d, small_d, height):
    profile = [(small_d / 2, 0), (large_d / 2, height), (0, height), (0, 0)]
    return s3d.revolve(name, profile)
