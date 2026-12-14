import math

import sand3d as s3d


def upper_hinge_strip_alone():
    b0 = upper_hinge_strip_body()
    return s3d.assembly("upper_hinge_strip_alone", b0)


def upper_hinge_strip_body():
    return s3d.group(
        "upper_hinge_strip_body",
        s3d.transform(upper_hinge_strip("upper_hinge_strip"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def upper_hinge_strip(name, length=673.1, width=63.5, thickness=12.7):
    strip = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    return s3d.at(strip, z=thickness / 2)
