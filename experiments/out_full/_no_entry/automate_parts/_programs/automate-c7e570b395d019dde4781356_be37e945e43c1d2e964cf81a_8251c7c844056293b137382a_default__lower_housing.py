import math

import sand3d as s3d


def lower_housing_alone():
    b0 = lower_housing_body()
    return s3d.assembly("lower_housing_alone", b0)


def lower_housing_body():
    return s3d.group(
        "lower_housing_body",
        s3d.transform(lower_housing("lower_housing"), x=0, y=0, z=333.43, rx=0, ry=0, rz=0),
    )


def lower_housing(name, width=1538.56, depth=500, height=666.85):
    body = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    top_z = height / 2
    large_frame = s3d.Frame((0, depth / 2, top_z), normal=(0, 1, 0), up=(0, 0, 1))
    small_x = width / 2 - 69.0
    small_frame = s3d.Frame((small_x, depth / 2, top_z), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(body, 1000, on=large_frame)
    s3d.hole(body, 50, on=small_frame)
    return body
