import math

import sand3d as s3d


def operating_handle_alone():
    b0 = operating_handle_body()
    return s3d.assembly("operating_handle_alone", b0)


def operating_handle_body():
    return s3d.group(
        "operating_handle_body",
        s3d.transform(operating_handle("operating_handle"), x=0, y=0, z=10.31, rx=0, ry=0, rz=0),
    )


def operating_handle(name, length=203.2, width=20.62, shaft_d=12.19, end_d=19.05, end_length=9.65):
    pitch = length - 2 * end_length
    shaft_length = pitch - 2 * (0.76)
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True), ry=90, x=0.76
    )
    collar = s3d.at(
        s3d.extrude("collar", s3d.circle(end_d), end_length, both=True), ry=90, x=-pitch / 2
    )
    other = s3d.transform(s3d.copy(collar), mirror="x")
    return s3d.join(shaft, collar, other)
