import math

import sand3d as s3d


def guide_rod_alone():
    b0 = guide_rod_body()
    return s3d.assembly("guide_rod_alone", b0)


def guide_rod_body():
    return s3d.group(
        "guide_rod_body",
        s3d.transform(guide_rod("guide_rod"), x=0, y=0, z=152.4, rx=0, ry=0, rz=0),
    )


def guide_rod(name, diameter=19.05, length=300.99, end_diameter=15.24, pitch=302.89):
    tip_length = (diameter - end_diameter) / 2
    shaft = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    lower = s3d.at(
        s3d.extrude("end", s3d.circle(end_diameter), tip_length, taper=-45, both=True), z=-pitch / 2
    )
    upper = s3d.at(
        s3d.extrude("end", s3d.circle(end_diameter), tip_length, taper=45, both=True), z=pitch / 2
    )
    return s3d.join(shaft, lower, upper)
