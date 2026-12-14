import math

import sand3d as s3d


def rotating_pin_alone():
    b0 = rotating_pin_body()
    return s3d.assembly("rotating_pin_alone", b0)


def rotating_pin_body():
    return s3d.group(
        "rotating_pin_body",
        s3d.transform(rotating_pin("rotating_pin"), x=0, y=0, z=9.06, rx=0, ry=0, rz=0),
    )


def rotating_pin(name, width=20.14, length=25, height=18.13, nose=8, relief_d=4.73):
    pin = s3d.loft(
        name,
        s3d.station(-length / 2, nose, nose, y=0.5, n=2),
        s3d.station(0, (width + nose) / 2, (height + nose) / 2, y=0.5 / 2, n=8),
        s3d.station(length / 2, width, height, n=100),
    )
    pin = s3d.at(pin, rx=-90)
    return nose_relief(pin, relief_d, length, -0.4, -0.5)


def nose_relief(pin, diameter, length, x, z):
    tool = s3d.at(s3d.sphere("relief", diameter), x=x, y=-length / 2, z=z - diameter / 2)
    return s3d.cut(pin, tool)
