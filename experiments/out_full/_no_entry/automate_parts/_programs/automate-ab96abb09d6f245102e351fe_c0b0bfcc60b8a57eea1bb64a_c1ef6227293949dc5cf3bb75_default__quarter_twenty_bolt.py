import math

import sand3d as s3d


def quarter_twenty_bolt_alone():
    b0 = quarter_twenty_bolt_body()
    return s3d.assembly("quarter_twenty_bolt_alone", b0)


def quarter_twenty_bolt_body():
    return s3d.group(
        "quarter_twenty_bolt_body",
        s3d.transform(
            quarter_twenty_bolt("quarter_twenty_bolt"), x=0, y=0, z=6.37, rx=0, ry=0, rz=0
        ),
    )


def quarter_twenty_bolt(name, shaft_d=6.35, shaft_l=88.9, head_r=5.56, head_t=6.35):
    shank = s3d.at(s3d.extrude("shank", s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=3.17)
    head = s3d.at(
        s3d.extrude("head", s3d.polygon(6, 2 * head_r), head_t, both=True), rx=90, y=-44.45
    )
    return s3d.join(shank, head)
