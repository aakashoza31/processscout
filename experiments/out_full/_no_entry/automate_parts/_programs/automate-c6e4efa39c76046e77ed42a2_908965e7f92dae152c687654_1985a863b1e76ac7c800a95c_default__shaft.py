import math

import sand3d as s3d


def shaft_alone():
    b0 = shaft_body()
    return s3d.assembly("shaft_alone", b0)


def shaft_body():
    return s3d.group(
        "shaft_body",
        s3d.transform(shaft("shaft"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def shaft(name, large_d=8, large_l=10, small_d=6, small_l=5):
    large = s3d.at(s3d.extrude("large", s3d.circle(large_d), large_l, both=True), rx=90, y=-2.5)
    small = s3d.at(s3d.extrude("small", s3d.circle(small_d), small_l, both=True), rx=90, y=5)
    s3d.join(large, small)
    return large
