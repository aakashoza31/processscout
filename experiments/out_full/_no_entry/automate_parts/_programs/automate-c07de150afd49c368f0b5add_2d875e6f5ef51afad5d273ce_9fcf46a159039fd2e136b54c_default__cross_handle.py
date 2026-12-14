import math

import sand3d as s3d


def cross_handle_alone():
    b0 = cross_handle_body()
    return s3d.assembly("cross_handle_alone", b0)


def cross_handle_body():
    return s3d.group(
        "cross_handle_body",
        s3d.transform(cross_handle("cross_handle"), x=0, y=0, z=33.74, rx=0, ry=0, rz=0),
    )


def cross_handle(name, length=127, diameter=25.4):
    radius = diameter / 2
    body = s3d.loft(
        name,
        s3d.station(-length / 2, diameter, diameter),
        s3d.station(-length * 0.38, radius * 1.72, radius * 1.72),
        s3d.station(-length * 0.24, radius * 1.55, radius * 1.55),
        s3d.station(0, diameter, diameter),
        s3d.station(length * 0.24, radius * 1.55, radius * 1.55),
        s3d.station(length * 0.38, radius * 1.72, radius * 1.72),
        s3d.station(length / 2, diameter, diameter),
    )
    body = s3d.at(body, ry=90)
    relief = s3d.at(s3d.box("relief", 5.84, 15.37, 6.86), z=-radius + 6.86 / 2)
    return s3d.cut(body, relief)
