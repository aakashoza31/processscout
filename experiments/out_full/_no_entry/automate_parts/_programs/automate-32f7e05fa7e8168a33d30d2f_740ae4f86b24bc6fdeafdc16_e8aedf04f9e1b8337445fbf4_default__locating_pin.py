import math

import sand3d as s3d


def locating_pin_alone():
    b0 = locating_pin_body()
    return s3d.assembly("locating_pin_alone", b0)


def locating_pin_body():
    return s3d.group(
        "locating_pin_body",
        s3d.transform(locating_pin("locating_pin"), x=0, y=0, z=21.8, rx=0, ry=0, rz=0),
    )


def locating_pin(name, shaft_d=10.8, shaft_l=35.6, head_d=14.8, head_l=3):
    shaft_center = 1
    head_center = 20.3
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), z=shaft_center)
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_l, both=True), z=head_center)
    end = s3d.at(s3d.sphere("end", shaft_d), z=shaft_center - shaft_l / 2 - shaft_d / 2)
    s3d.join(shaft, head, end)
    return shaft
