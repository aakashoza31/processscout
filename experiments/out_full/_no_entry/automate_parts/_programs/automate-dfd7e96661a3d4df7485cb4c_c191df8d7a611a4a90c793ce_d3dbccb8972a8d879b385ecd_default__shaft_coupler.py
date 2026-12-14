import math

import sand3d as s3d


def shaft_coupler_alone():
    b0 = shaft_coupler_body()
    return s3d.assembly("shaft_coupler_alone", b0)


def shaft_coupler_body():
    return s3d.group(
        "shaft_coupler_body",
        s3d.transform(shaft_coupler("shaft_coupler"), x=0, y=0, z=8, rx=0, ry=0, rz=0),
    )


def shaft_coupler(name, length=30, diameter=16):
    large = s3d.extrude("large_shaft", s3d.circle(diameter), length / 3, both=True)
    small = s3d.extrude("small_shaft", s3d.circle(diameter * 14 / 16), length * 2 / 3, both=True)
    large = s3d.at(large, x=-length / 3, ry=90)
    small = s3d.at(small, x=length / 6, ry=90)
    part = s3d.join(large, small)
    s3d.hole(part, 6, on=s3d.Frame(origin=(-9, 0, 0), normal=(0, 1, 0)), depth=16)
    return part
