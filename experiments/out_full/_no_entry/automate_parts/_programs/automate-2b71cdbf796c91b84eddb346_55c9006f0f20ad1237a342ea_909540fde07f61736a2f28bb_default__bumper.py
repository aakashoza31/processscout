import math

import sand3d as s3d


def bumper_alone():
    b0 = bumper_body()
    return s3d.assembly("bumper_alone", b0)


def bumper_body():
    return s3d.group(
        "bumper_body",
        s3d.transform(bumper("bumper"), x=0, y=0, z=4.45, rx=0, ry=0, rz=0),
    )


def bumper(name, width=12.7, length=76.2, height=8.89):
    wall = 2.54
    section = s3d.poly(
        [
            (-length / 2, -height / 2),
            (length / 2, -height / 2),
            (length / 2, height / 2),
            (length / 2 - wall, height / 2),
            (length / 2 - wall, -height / 2 + wall),
            (-length / 2 + wall, -height / 2 + wall),
            (-length / 2 + wall, height / 2),
            (-length / 2, height / 2),
        ]
    )
    shape = s3d.extrude(name, section, width, both=True)
    return s3d.at(shape, rx=90, rz=90)
