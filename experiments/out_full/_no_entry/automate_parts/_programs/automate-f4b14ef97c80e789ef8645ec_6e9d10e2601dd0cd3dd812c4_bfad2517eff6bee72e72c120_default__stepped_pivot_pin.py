import math

import sand3d as s3d


def stepped_pivot_pin_alone():
    b0 = stepped_pivot_pin_body()
    return s3d.assembly("stepped_pivot_pin_alone", b0)


def stepped_pivot_pin_body():
    return s3d.group(
        "stepped_pivot_pin_body",
        s3d.transform(stepped_pivot_pin("stepped_pivot_pin"), x=0, y=0, z=5.5, rx=0, ry=0, rz=0),
    )


def stepped_pivot_pin(name, d1=7, d2=9, d3=11, l1=3.75, l2=3.75, l3=2.5):
    shaft1 = s3d.at(s3d.extrude("shaft1", s3d.circle(d1), l1, both=True), y=3.125, rx=90)
    shaft2 = s3d.at(s3d.extrude("shaft2", s3d.circle(d2), l2, both=True), y=-0.625, rx=90)
    shaft3 = s3d.at(s3d.extrude("shaft3", s3d.circle(d3), l3, both=True), y=-3.75, rx=90)
    return s3d.join(shaft1, shaft2, shaft3)
