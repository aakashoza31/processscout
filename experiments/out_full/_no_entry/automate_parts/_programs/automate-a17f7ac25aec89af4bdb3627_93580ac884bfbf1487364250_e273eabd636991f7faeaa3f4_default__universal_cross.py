import math

import sand3d as s3d


def universal_cross_alone():
    b0 = universal_cross_body()
    return s3d.assembly("universal_cross_alone", b0)


def universal_cross_body():
    return s3d.group(
        "universal_cross_body",
        s3d.transform(universal_cross("universal_cross"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def universal_cross(name, shaft_d=25.4, shaft_l=25.4, bore_d=12.7):
    cross = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), 2 * shaft_l, both=True), ry=90)
    other = s3d.at(s3d.extrude("transverse", s3d.circle(shaft_d), 2 * shaft_l, both=True), rx=90)
    cross = s3d.join(cross, other)
    cross = cross_bores(cross, bore_d, shaft_l)
    return cross


def cross_bores(part, diameter, length):
    s3d.hole(part, diameter, on=s3d.Frame((length, 0, 0), normal=(1, 0, 0)))
    s3d.hole(part, diameter, on=s3d.Frame((0, length, 0), normal=(0, 1, 0)))
    return part
