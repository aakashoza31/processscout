import math

import sand3d as s3d


def pen_holder_alone():
    b0 = pen_holder_body()
    return s3d.assembly("pen_holder_alone", b0)


def pen_holder_body():
    return s3d.group(
        "pen_holder_body",
        s3d.transform(pen_holder("pen_holder"), x=0, y=0, z=5.08, rx=0, ry=0, rz=0),
    )


def pen_holder(name, length=94.4, width=20.68, height=10.16, shoulder=5.34, flange=3, stop=9.47):
    half_h = height / 2
    waist = height / 4
    bottom = height / 2
    profile = s3d.poly(
        [
            (-half_h, -width / 2),
            (-half_h, width / 2),
            (flange - half_h, width / 2),
            (flange - half_h, shoulder),
            (0, shoulder),
            (waist, waist),
            (half_h, bottom),
            (half_h, -bottom),
            (waist, -waist),
            (0, -shoulder),
            (flange - half_h, -shoulder),
            (flange - half_h, -width / 2),
        ]
    )
    rail = s3d.at(s3d.extrude(name, profile, length, both=True), ry=90)
    return add_stop(rail, length, width, height, stop)


def add_stop(rail, length, width, height, stop):
    block = s3d.at(
        s3d.extrude("stop", s3d.rect(stop, width), height, both=True), x=-(length - stop) / 2
    )
    return s3d.join(rail, block)
